# CCINP TPC — Physique 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/51441cde555e6482734055327a308e7f22c98e4e#diff-e21bf44c2a114fb7d3f1fc4fcc218a4c9d89d6ebd8068cc662106e1de74ab3ec) |

## Présentation du sujet

Épreuve de Physique du concours CCINP, filière TPC, session 2020 (lundi 4 mai, 14 h–18 h, durée **4 h**, calculatrices autorisées). Le sujet comporte **deux problèmes indépendants**, soit **50 questions** au total :

- **Problème 1 — « Canal de la paix » mer Rouge → mer Morte (Q1–Q31)** : ce problème en trois parties enchaîne un bilan hydrologique de la mer Morte (Q1–Q3), un modèle cinétique simplifié de l'évaporation à l'interface eau/air (Q4–Q11), une étude de l'écoulement laminaire de Poiseuille dans le pipeline avec sa limite de validité (Q12–Q19), puis un bilan énergétique complet : Bernoulli, pertes de charge et diagramme de Moody (Q20–Q26), enfin l'étude de la turbine hydroélectrique et l'optimisation de sa puissance (Q27–Q31).
- **Problème 2 — Le four à micro-ondes (Q32–Q50)** : lecture des spécifications et longueur d'onde (Q32–Q33) ; étude du réseau métallique de la porte, qui réfléchit les micro-ondes mais laisse passer la lumière visible (Q34–Q38) ; confinement des ondes dans la cavité : équations de Maxwell, équation de d'Alembert, ondes stationnaires et modes propres (Q39–Q45) ; pénétration de l'onde dans le métal (ARQS, profondeur de peau, vecteur de Poynting) (Q46–Q50).

**Notions mobilisées et modèles fournis** : bilans de masse et d'énergie, modèle cinétique des gaz parfaits, pression de vapeur saturante et loi de Clausius-Clapeyron, écoulement visqueux de Poiseuille et nombre de Reynolds, premier principe en système ouvert et relation de Bernoulli, pertes de charge (Darcy-Weisbach, Moody), équations de Maxwell, propagation et équation de d'Alembert, ondes stationnaires dans une cavité, régime quasi-stationnaire et effet de peau dans un conducteur, vecteur de Poynting.

**Difficulté et gestion du temps** : 4 h pour 50 questions, soit environ 4–5 minutes par question en moyenne : il faut avancer sans s'arrêter. Les questions de calcul direct rapportent vite (Q1–Q3, Q6–Q7, Q15–Q18, Q23, Q25–Q26, Q30–Q31, Q33, Q48, Q50) ; les questions de démonstration (Q14, Q21, Q27–Q29, Q36, Q40, Q42) demandent de la méthode mais sont guidées par l'énoncé. **Questions abordables à ne pas manquer** : Q1–Q3 (bilan volumique), Q8–Q11 (lecture de formules), Q16–Q17 (définitions), Q22–Q23 (interprétation), Q32–Q33 (lecture du document et $\lambda=c/f$), Q34–Q35, Q41–Q42 (conditions aux limites), Q46–Q47 (ARQS et forme réelle).

## Problème 1, partie I — Modèle dynamique de l'évaporation de l'eau de la mer Morte (Q1–Q11)

Cette partie commence par un bilan volumique concret sur la mer Morte (Q1–Q3), puis construit un modèle cinétique microscopique du flux d'évaporation à l'interface liquide/vapeur (Q4–Q11). **Rappel de cours** : bilan d'une grandeur extensive sur un volume de contrôle fixe ; gaz parfait $p = n k_B T$ ; à l'équilibre liquide-vapeur, la pression partielle de la vapeur vaut la pression de vapeur saturante $p_S(T)$, qui croît avec $T$ dans le domaine étudié (loi de Clausius-Clapeyron).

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
> Quels sont les apports d'eau du lac ? Quel phénomène réduit son volume ?

> [!INDICATION]
> Convertir le débit du Jourdain (m³/s) en volume annuel (1 an = 3,1536×10⁷ s), et la pluviométrie (mm/an) en volume (hauteur × surface).

> [!INDICATION]
> Quel signe faut-il donner à la variation de stock calculée à partir de Q1 ? Isoler ensuite la hauteur évaporée.

#### Solution
Bilan volumique annuel sur la mer Morte (surface $S = 6{,}37\times10^{8}\ \text{m}^{2}$). L'apport du Jourdain sur un an ($T_{an} = 3{,}1536\times10^{7}$ s) :

$$V_J = D_V T_{an} \approx 5{,}05\times10^{8}\ \text{m}^{3}$$

La pluviométrie ($h_p = 60$ mm $= 6{,}0\times10^{-2}$ m) apporte :

$$V_p = h_p S \approx 3{,}8\times10^{7}\ \text{m}^{3}$$

La variation de volume est négative. Sur l'année, $-V_{\text{perdu}}=V_J+V_p-V_{\text{évap}}$. On en déduit le volume évaporé.

$$V_{\text{évap}} = V_{\text{perdu}} + V_J + V_p \approx 1{,}18\times10^{9}\ \text{m}^{3}$$

soit une hauteur d'eau évaporée :

$$\boxed{h_{\text{évap}} = \frac{V_{\text{évap}}}{S} \approx 1{,}85\ \text{m en un an}}$$

> [!METHODE]
> Sur une année, écrire « entrées − sorties = variation du stock » avec des volumes en m³. Pour travailler en débits, diviser tous les termes par la même durée.

### Q3
> [!INDICATION]
> Quel terme du bilan de Q2 disparaît si le Jourdain est à sec ?

> [!INDICATION]
> Comparer à la baisse actuelle (1 m/an) et conclure sur le phénomène dominant.

#### Solution
Sans apport du Jourdain, la baisse annuelle vaut :

$$\Delta h = h_{\text{évap}} - h_p \approx 1{,}79\ \text{m}$$

$$\boxed{\Delta h \approx 1{,}8\ \text{m par an}}$$

**Commentaire** : la baisse passerait de 1 m/an à ~1,8 m/an (presque le double) : l'évaporation est le phénomène dominant, le Jourdain ne compensait qu'environ 0,8 m/an.

### Q4
> [!INDICATION]
> Quelle est l'unité du flux de $\vec j_L$ à travers l'élément de surface ? Comment passer de ce débit à une masse ?

#### Solution
$$\boxed{\text{d}m = \vec{j}_L\cdot\text{d}\vec{S}\, \text{d}t}$$

Avec $\vec{j}_L = j_L\,\vec{u}$ normale à l'interface vers le gaz : $\text{d}m = j_L\, \text{d}S\, \text{d}t$.

### Q5
> [!INDICATION]
> Parmi les molécules de la colonne de la figure 4, quelle fraction se dirige vers le bas ?

> [!INDICATION]
> Quelle distance maximale peut séparer de l'interface une molécule qui l'atteint pendant $\mathrm dt$ ?

#### Solution
Notons $u=u^*$ la vitesse quadratique moyenne et $m=m^*$ la masse d'une molécule. Seules les molécules dirigées vers le bas à une distance inférieure à $u\,\mathrm dt$ atteignent l'interface pendant $\mathrm dt$. La colonne a donc pour volume $u\,\mathrm dt\,\mathrm dS$. Un tiers des molécules se déplace selon l'axe vertical et la moitié de celles-ci vers le bas. Il arrive donc

$$\text{d}N = \frac{1}{6}\, n_V\, \text{d}S\, u\, \text{d}t$$

et leur masse :

$$\boxed{\text{d}m_{G} = m\,\text{d}N = \frac{1}{6}\, m\, n_V\, u\, \text{d}S\, \text{d}t}$$

### Q6
> [!INDICATION]
> Ramener le résultat de Q5 à l'unité de surface et de temps. Comment éliminer $n_V$ à l'aide de l'équation d'état du gaz parfait ?

> [!INDICATION]
> Remplacer enfin $u$ par $\sqrt{3RT/M}$ et simplifier la racine.

#### Solution
On divise la masse de Q5 par l'aire et la durée. Avec $p_V=n_V k_B T$ et $m/k_B=M/R$, on trouve

$$j_G = \frac{1}{6}\, m\, n_V\, u = \frac{p_V M u}{6 R T}$$

On remplace ensuite $u$ par $\sqrt{3RT/M}$.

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
> Comparer les variations relatives de $p_S(T)$ et de $\sqrt T$. Que donne la dérivée logarithmique de $j_L$ ?

#### Solution
D'après Q7, $j_L$ est proportionnel à $p_S(T)/\sqrt T$. La loi fournie donne, avec $T$ en kelvins,

$$\frac{1}{j_L}\frac{\mathrm d j_L}{\mathrm dT} = \frac{1}{T^2}\left(\frac{L_V}{R}-\frac{T}{2}\right).$$

Sur la figure 5, $p_S$ passe d'environ $0{,}006$ bar à $0{,}125$ bar entre 273 et 323 K. On en déduit

$$\frac{L_V}{R}\approx\frac{\ln(0{,}125/0{,}006)}{1/273-1/323}\approx 5{,}4\times 10^3\ \text{K}.$$

Cette valeur dépasse largement $T/2$ sur tout l'intervalle. **Le flux d'évaporation augmente donc fortement avec la température.**

### Q10
> [!INDICATION]
> Orienter l'axe vertical vers le gaz. Comment combiner les deux courants de sens opposés ?

> [!INDICATION]
> Discuter le signe de $p_S - p_V$ : évaporation nette, équilibre, condensation.

#### Solution
À température commune $T$, on suppose que le flux sortant du liquide conserve la valeur de Q7, indépendante de $p_V$. Le flux de condensation reste celui de Q6. En comptant positivement les transferts vers le gaz, on obtient

$$\boxed{j_T = j_L - j_G = \frac{p_S(T) - p_V}{2}\sqrt{\frac{M}{3RT}}}$$

**Commentaire** : $j_T > 0$ si $p_V < p_S$ (évaporation nette), $j_T = 0$ si $p_V = p_S$, $j_T < 0$ si $p_V > p_S$ (condensation). À température fixée, une baisse de la pression partielle de vapeur augmente le flux net.

### Q11
> [!INDICATION]
> Repérer ce qui augmente la densité de flux de Q10. Pour le débit total, quelle grandeur géométrique intervient aussi ?

#### Solution
D'après Q10, **chauffer le liquide** augmente $p_S(T)$ et **renouveler l'air par de l'air plus sec** réduit $p_V$ au voisinage de la surface. Abaisser la pression totale n'agit dans ce modèle que si cela réduit $p_V$.

**Augmenter l'aire d'échange** accroît le débit total d'évaporation $j_T S$ à densité de flux uniforme inchangée.

#### Compléments de cours — Problème 1, partie I (bilan hydrologique et évaporation)

**Bilan volumique d'un lac.** La dérivée du volume stocké est la somme des débits entrants (fleuve, pluie) moins celle des débits sortants (évaporation, pompage). Pour obtenir un volume annuel, multiplier le débit moyen en m³/s par $T_{an}=365\times24\times3600=3{,}1536\times10^7$ s. Pour la pluie, multiplier la hauteur cumulée sur l'année par la surface.

**Modèle cinétique simplifié de l'interface liquide-vapeur.** Dans un gaz parfait à la température $T$, on remplace la distribution des vitesses par une vitesse unique $u = \sqrt{3RT/M}$ (vitesse quadratique moyenne) répartie également selon les trois directions, la moitié des molécules allant dans chaque sens : la fraction se dirigeant vers l'interface est donc $1/6$. Le flux de molécules frappant une paroi vaut $\frac{1}{6} n_V u$ (par unité de surface et de temps).

En masse, avec $p_V = n_V k_B T$ et $m = M/N_A$ : $j_G = \frac{p_V}{2}\sqrt{M/(3RT)}$.

**Pression de vapeur saturante.** À l'équilibre liquide-vapeur, la pression partielle de vapeur vaut $p_S(T)$ ; la loi de Clausius-Clapeyron intégrée à enthalpie molaire de vaporisation constante $p_S(T) = p_{S0}\exp[\frac{L_V}{R}(\frac{1}{T_0}-\frac{1}{T})]$ montre que $p_S$ croît avec $T$. Hors équilibre, le flux net d'évaporation vaut $j_T = \frac{p_S(T)-p_V}{2}\sqrt{M/(3RT)}$ : il est nul à l'équilibre, positif si l'air est « sec » ($p_V < p_S$), négatif en cas de condensation (rosée).

## Problème 1, partie II — Analyse de l'écoulement dans le pipeline (Q12–Q19)

Cette partie établit le profil de Poiseuille par un bilan de quantité de mouvement sur un cylindre de fluide (Q12–Q14), puis la loi de Hagen-Poiseuille et la résistance hydraulique (Q15–Q17), et enfin l'application numérique qui montre la limite du modèle laminaire (Q18–Q19). **Rappel de cours** : écoulement stationnaire incompressible ; force de viscosité de la veine 1 sur la veine 2 de la figure 7, $-\eta S(\mathrm dv_x/\mathrm dy)\,\vec u_x$ ; théorème de la résultante dynamique ; nombre de Reynolds $Re = \rho V d/\eta$ ( $d$ = diamètre), transition laminaire/turbulent vers $Re \sim 2\times10^{3}$.

Données : $\rho = 1{,}1\times10^{3}\ \text{kg·m}^{-3}$ ; $\eta = 1{,}1\times10^{-3}\ \text{Pa·s}$ ; $l = 2{,}0\times10^{5}\ \text{m}$ ; $d = 3{,}0\ \text{m}$ ( $R = 1{,}5\ \text{m}$) ; $g = 9{,}8\ \text{m·s}^{-2}$.

L'unité imprimée pour $g$ à la page 6 comporte une coquille.

### Q12
> [!INDICATION]
> Que signifie « régime stationnaire » pour le champ de vitesse ? Que vaut alors l'intégrale de $\rho\vec{v}$ sur le volume fixe du cylindre ?

#### Solution
En régime stationnaire, $\vec{v}(M)$ ne dépend pas du temps : la quantité de mouvement $\iiint\rho\vec{v}\,\text{d}\tau$ du fluide contenu dans le cylindre fixe est constante.

Comme le profil $v(r)$ est identique sur les deux bases, chaque anneau de même rayon y transporte le même débit de quantité de mouvement. Aucun fluide ne traverse la surface latérale. Les flux entrant et sortant se compensent donc eux aussi.

### Q13
> [!INDICATION]
> Distinguer les bases et la surface latérale du cylindre. Quelles actions normales et tangentielles s'exercent sur chacune ?

#### Solution
- pression en $x=0$ : $P_1\pi r^{2}\,\vec{u_x}$ ; en $x=l$ : $-P_2\pi r^{2}\,\vec{u_x}$ ;
- pression latérale de résultante nulle par symétrie de révolution,
- viscosité latérale exercée par la veine extérieure sur la veine intérieure. L'action est opposée à celle de la figure 7, donc $\vec F_{\text{visq}} = 2\pi r l\,\eta\,(\mathrm dv/\mathrm dr)\,\vec u_x$. Elle freine le fluide si le profil décroît vers la paroi.
- la pesanteur est négligée.

### Q14
> [!INDICATION]
> Dans le bilan de quantité de mouvement, que devient la différence entre flux sortant et flux entrant ?

> [!INDICATION]
> En déduire $\text{d}v_x/\text{d}r$, puis intégrer de $r$ à $R$ avec la condition d'adhérence $v_x(R) = 0$ à la paroi.

#### Solution
Les flux de quantité de mouvement se compensent (Q12). Le théorème de la résultante dynamique en régime stationnaire donne donc une résultante nulle. En projection sur l'axe du tube, on obtient

$$
\begin{aligned}
\pi r^2(P_1-P_2)+2\pi r l\,\eta\,\frac{\mathrm dv}{\mathrm dr}&=0,\\
\frac{\mathrm dv}{\mathrm dr}&=-\frac{r(P_1-P_2)}{2\eta l}.
\end{aligned}
$$

En intégrant entre $r$ et $R$, avec $v(R)=0$ par adhérence, on trouve un profil parabolique maximal sur l'axe.

$$\boxed{\vec v(M) = \frac{R^{2}-r^{2}}{4\eta l}(P_1-P_2)\,\vec u_x}$$

> [!METHODE]
> Pour un volume ouvert, le régime stationnaire annule la variation de quantité de mouvement stockée. Pour conclure que la résultante des forces est nulle, vérifier aussi la compensation des flux de quantité de mouvement.

### Q15
> [!INDICATION]
> Le débit volumique est le flux de $\vec{v}$ à travers la section droite : intégrer $v(r)$ sur le disque de rayon $R$.

#### Solution
En décomposant le disque en anneaux d'aire $2\pi r\,\mathrm dr$, on obtient

$$
\begin{aligned}
D_V &= \int_0^R v(r)\,2\pi r\,\mathrm dr\\
&=\frac{\pi(P_1-P_2)}{2\eta l}\left[\frac{R^2 r^2}{2}-\frac{r^4}{4}\right]_0^R.
\end{aligned}
$$

Avec $S=\pi R^2$, on retrouve la loi de Hagen-Poiseuille.

$$\boxed{D_V = \frac{\pi R^4}{8\eta l}(P_1-P_2)}$$

### Q16
> [!INDICATION]
> Quelle loi de l'électrocinétique relie tension et intensité ? Quelles grandeurs jouent ces deux rôles dans la loi de Q15 ?

> [!INDICATION]
> Comparer la dépendance en $R$ de $R_{hyd}$ et d'une résistance électrique $\rho_{el} l/S$.

#### Solution
Par analogie avec la **loi d'Ohm** $U=RI$, on définit $R_{hyd}$ par $P_1-P_2=R_{hyd}D_V$. La loi de Q15 donne alors

$$\boxed{R_{hyd} = \frac{8\eta l}{\pi R^{4}} = \frac{8\eta l}{S R^{2}}}$$

**Commentaire** : $R_{hyd} \propto R^{-4}$ alors que $R_{el}=\rho_{el}l/(\pi R^2)\propto R^{-2}$ : la résistance hydraulique est beaucoup plus sensible au rayon.

> [!PIEGE]
> Ne pas écrire $R_{hyd} \propto 1/R^{2}$ : le débit volumique d'un profil parabolique fait intervenir $R^{4}$ (la vitesse moyenne dépend déjà de $R^{2}$).

### Q17
> [!INDICATION]
> Quelle vitesse uniforme donnerait le même débit à travers la section ?

#### Solution
La vitesse débitante est la vitesse moyenne sur la section $S$. Par Q15,

$$\boxed{V = \frac{D_V}{S} = \frac{R^2}{8\eta l}(P_1-P_2)}$$

Elle vaut la moitié de la vitesse sur l'axe, $v(0)$.

### Q18
> [!INDICATION]
> Calculer $R_{hyd}$ avec les données ; estimer $\Delta P$ par la chute hydrostatique $\rho g \times 423$ m (document 1).

> [!INDICATION]
> En déduire $D_V = \Delta P/R_{hyd}$ puis $V = D_V/S$ ( $S = \pi R^{2}$ ).

#### Solution
$$R_{hyd} = \frac{8 \times 1{,}1\times10^{-3} \times 2{,}0\times10^{5}}{\pi \times (1{,}5)^{4}} = \frac{1760}{15{,}90} \approx 1{,}1\times10^{2}\ \text{Pa·s·m}^{-3}$$

$$\Delta P = \rho g (Z_{rou}-Z_{mor}) = 1{,}1\times10^{3} \times 9{,}8 \times 423 \approx 4{,}6\times10^{6}\ \text{Pa}$$

$$
\begin{aligned}
D_V&=\frac{\Delta P}{R_{hyd}}\approx 4{,}1\times10^{4}\ \text{m}^{3}/\text{s},\\
V&=\frac{D_V}{\pi R^{2}}\approx 5{,}8\times10^{3}\ \text{m/s}.
\end{aligned}
$$

### Q19
> [!INDICATION]
> Comparer la longueur figurant dans la formule de Q19 avec celle qui définit l'abscisse de la figure 9. Quel nombre faut-il comparer au seuil de transition ?

#### Solution
Avec la longueur $l$ de la formule imprimée en Q19, on obtient

$$\boxed{Re_l = \frac{\rho V l}{\eta} \approx 1{,}2\times10^{15}}.$$

Pour déterminer le régime, la figure 9 utilise le **diamètre** $d$ de la conduite. Avec la vitesse de Q18,

$$\boxed{Re_d = \frac{\rho V d}{\eta} \approx 1{,}7\times10^{10}}$$

L'écoulement est **très turbulent** : la loi de Hagen-Poiseuille (qui suppose le régime laminaire) **n'est pas applicable** — la vitesse de ~5,8 km/s obtenue est d'ailleurs absurde, ce qui le confirme.

> [!PIEGE]
> Le seuil de transition de l'ordre de $2\times10^3$ concerne $Re_d$. Il ne s'applique pas à $Re_l$.

#### Compléments de cours — Problème 1, partie II (Poiseuille et limite de validité)

**Profil de Poiseuille.** Pour un écoulement laminaire établi, stationnaire et incompressible d'un fluide newtonien de viscosité $\eta$ dans une conduite cylindrique de rayon $R$, le bilan de quantité de mouvement sur un cylindre de fluide de rayon $r$ (flux de quantité de mouvement identiques aux deux extrémités) donne $\frac{\text{d}v_x}{\text{d}r} = -\frac{r\Delta P}{2\eta l}$, d'où avec $v_x(R)=0$ :

$$v_x(r) = \frac{R^{2}-r^{2}}{4\eta l}\Delta P$$

**Loi de Hagen-Poiseuille et résistance hydraulique.** $D_V = \iint v_x\,\text{d}S = \frac{\pi R^{4}}{8\eta l}\Delta P$. Par analogie avec la loi d'Ohm, $\Delta P = R_{hyd}D_V$ avec $R_{hyd} = \frac{8\eta l}{\pi R^{4}}$ : en série comme des résistances électriques, en parallèle les débits s'ajoutent. La vitesse débitante $V = D_V/(\pi R^{2}) = v_x(0)/2$.

**Validité : nombre de Reynolds.** $Re = \frac{\rho V d}{\eta}$ (diamètre $d$) ; écoulement laminaire tant que $Re \lesssim 2\times10^{3}$, puis zone de transition avant le régime turbulent. Ici, le modèle laminaire prédit $V \approx 5{,}8$ km/s et $Re \approx 1{,}7\times10^{10}$ : contradiction, le modèle laminaire ne s'applique pas — c'est l'objet de la partie III (pertes de charge turbulentes).

## Problème 1, partie III — Bilan énergétique (Q20–Q31)

Cette partie remplace le modèle laminaire par une étude énergétique globale : premier principe en système ouvert (Q20), relation de Bernoulli et pression totale (Q21–Q22), pertes de charge du pipeline (Q23), loi de Darcy-Weisbach et diagramme de Moody (Q24–Q26), puis turbine : bilan de $P_{tot}$ par tronçons (Q27–Q29) et maximisation de la puissance (Q30–Q31). **Rappel de cours** : premier principe pour un système ouvert en régime stationnaire, par unité de masse : $\Delta h + \Delta e_c + \Delta e_p = w_u + q$ ; pour l'écoulement incompressible, adiabatique et réversible sans machine de Q21, $h = u + p/\rho$ avec $\Delta u = 0$, d'où Bernoulli ; en présence de pertes, $P_{tot} = p + \rho v^{2}/2 + \rho gz$ diminue le long de l'écoulement (Darcy-Weisbach : $\Delta P_{tot} = -f\frac{l}{d}\frac{\rho V^{2}}{2}$).

### Q20
> [!INDICATION]
> Délimiter un tronçon fixe. Quelle tranche de fluide faut-il lui adjoindre à l'instant $t$ pour suivre les mêmes particules jusqu'à $t+\mathrm dt$ ?

> [!INDICATION]
> Écrire le premier principe pour le système fermé. Quels travaux de pression aux deux sections font apparaître l'enthalpie ?

#### Solution
Le **système ouvert** $\Sigma$ est le volume fixe entre les sections 1 et 2. En régime stationnaire, la même masse $\mathrm dm=D_m\,\mathrm dt$ entre et sort pendant $\mathrm dt$. Le **système fermé** comprend les mêmes particules aux deux instants représentés.

```text
                 1                     2
Sens du débit    |-------------------->|
À t       [ dm  ]|     contenu de Σ    |
À t + dt         |     contenu de Σ    |[ dm  ]
```

À $t$, on prend le contenu de $\Sigma$ et la tranche entrante. À $t+\mathrm dt$, on retrouve le contenu de $\Sigma$ et la tranche sortie.

L'énergie stockée dans $\Sigma$ est constante. En posant $\Delta X=X_2-X_1$, la variation d'énergie du système fermé est donc $\mathrm dm\,\Delta(u+e_c+e_p)$.

La pression pousse à l'entrée et résiste à la sortie. Son travail vaut

$$\delta W_p=p_1\frac{\mathrm dm}{\rho_1}-p_2\frac{\mathrm dm}{\rho_2}.$$

Le premier principe, divisé par $\mathrm dm$, donne

$$\Delta(u+e_c+e_p)=w_u+q+\frac{p_1}{\rho_1}-\frac{p_2}{\rho_2}.$$

En regroupant les termes de pression avec l'énergie interne massique selon $h=u+p/\rho$, on obtient

$$\boxed{\Delta h+\Delta e_c+\Delta e_p=w_u+q}$$

### Q21
> [!INDICATION]
> Quels échanges sont nuls ? Une particule de fluide incompressible peut-elle recevoir du travail de compression ?

#### Solution
La conduite est calorifugée ($q=0$) et le fluide ne reçoit aucun travail utile ($w_u=0$). Avec $e_p=gz$, le premier principe donne

$$\Delta\left(h + \frac{v^{2}}{2} + gz\right) = 0$$

Pour une particule de fluide en évolution adiabatique réversible, la variation d'énergie interne massique est le travail de compression $\mathrm du=-p\,\mathrm d(1/\rho)$. Elle est nulle par incompressibilité. Ainsi $\Delta h=\Delta p/\rho$ et

$$\Delta\left(\frac{p}{\rho} + \frac{v^{2}}{2} + gz\right) = 0$$

$$\boxed{\Delta p + \frac{\rho}{2}\Delta(v^{2}) + \rho g\,\Delta z = 0}\quad\text{(Bernoulli)}$$

> [!METHODE]
> Bernoulli = premier principe en système ouvert + fluide incompressible parfait + adiabatique + sans machine : à retenir sous la forme $\Delta(p/\rho + v^{2}/2 + gz) = 0$.

### Q22
> [!INDICATION]
> $P_{tot} = p + \rho v^{2}/2 + \rho gz$ : reconnaître trois énergies par unité de volume (lesquelles ?).

> [!INDICATION]
> Si expérimentalement $\Delta P_{tot} \neq 0$ le long de l'écoulement, que peut-on conclure sur la validité de Bernoulli ?

#### Solution
$P_{tot}$ est l'énergie mécanique totale **par unité de volume** (J/m³) : énergie de pression $p$, cinétique $\rho v^{2}/2$, potentielle de pesanteur $\rho gz$. Si $\Delta P_{tot} \neq 0$, la relation de Bernoulli n'est pas vérifiée : il y a des **pertes de charge** (dissipation visqueuse) ou un échange avec une machine.

### Q23
> [!INDICATION]
> Sous les hypothèses de Q23, quel terme de $P_{tot}$ varie entre les deux extrémités ? Repérer le sens de l'écoulement sur la figure 2.

#### Solution
De la mer Rouge vers la mer Morte, l'altitude baisse de 423 m. Les variations de pression et de vitesse sont négligées, donc

$$\Delta P_{tot} = \rho g(Z_{mor}-Z_{rou}) = -\rho g \times 423\ \text{m}$$

$$\boxed{\Delta P_{tot} = -1{,}1\times10^{3} \times 9{,}8 \times 423 \approx -4{,}6\times10^{6}\ \text{Pa}}$$

**Commentaire** : la pression totale chute de ~4,6 MPa le long du pipeline : ce sont les pertes de charge dissipées par viscosité/turbulence.

### Q24
> [!INDICATION]
> Relever la rugosité en millimètres dans l'encart de la figure 9. Après conversion, situer $\varepsilon/d$ entre deux courbes et les suivre vers les grands nombres de Reynolds.

#### Solution
Dans l'encart de la figure 9, la ligne « conduite d'eau potable ancienne » donne $\varepsilon=1{,}0\ \text{mm}$. On obtient

$$\frac{\varepsilon}{d}=\frac{1{,}0\times10^{-3}}{3{,}0}\approx 3{,}3\times10^{-4}.$$

À droite du diagramme, les courbes de rugosités relatives $2\times10^{-4}$ et $5\times10^{-4}$ tendent vers des valeurs voisines de $0{,}014$ et $0{,}017$. Par interpolation, on retient pour la suite

$$\boxed{f\approx 0{,}015}$$

> [!PIEGE]
> La colonne de l'encart donne une longueur. Les valeurs portées à droite du graphique sont des rapports sans dimension. Le coefficient de friction se lit sur l'axe de gauche.

### Q25
> [!INDICATION]
> Isoler $V^2$ dans la définition de $f$ en faisant attention au signe de $\Delta P_{tot}$. Quelle aire utiliser pour calculer le débit ?

#### Solution
La définition $f=2d\,|\Delta P_{tot}|/(\rho V^2 l)$ fait intervenir la valeur absolue de la variation de pression totale. Avec Q23 et Q24,

$$V^2=\frac{2dg(Z_{rou}-Z_{mor})}{fl}\approx 8{,}29\ \text{m}^2\,\text{s}^{-2}.$$

$$\boxed{V\approx 2{,}88\ \text{m/s}}$$

Pour la section $S=\pi d^2/4$ du pipeline, on en déduit

$$\boxed{D_V=VS\approx 20{,}35\ \text{m}^3/\text{s}}$$

On garde des chiffres de calcul pour le bilan suivant. On vérifie que $Re_d\approx 8{,}6\times10^6$, en accord avec le régime très turbulent.

### Q26
> [!INDICATION]
> Reprendre le bilan volumique annuel de Q2 en ajoutant l'apport du pipeline ($D_V \times T_{an}$) ; conclure sur le signe de la variation de niveau.

#### Solution
Notons $S_{\text{mer}}=6{,}37\times10^8\ \text{m}^2$ la surface de la mer Morte. Les apports du Jourdain et de la pluie, diminués de l'évaporation, correspondent déjà à une baisse de 1 m en un an (Q1–Q2). Le pipeline ajoute $D_V T_{an}\approx 6{,}42\times10^8\ \text{m}^3$.

$$\boxed{\Delta h=\frac{D_V T_{an}}{S_{\text{mer}}}-1\ \text{m}\approx +0{,}008\ \text{m en un an}}$$

Le niveau serait **pratiquement stable**. Le débit de compensation vaut environ $20{,}2\ \text{m}^3/\text{s}$. La précision de la lecture graphique ne permet pas d'affirmer le signe de l'écart. À titre d'exemple, avec $f=0{,}016$, la même méthode donnerait une baisse d'environ 2 cm sur un an.

### Q27
> [!INDICATION]
> Entre E et S, quel terme de la pression totale varie encore si l'on néglige les variations de pression statique et de vitesse ?

> [!INDICATION]
> Isoler la hauteur de chute dans la formule de la puissance fournie par l'énoncé. Exprimer la vitesse à l'aide du débit et du diamètre.

#### Solution
La définition de la pression totale donne, à pression statique et vitesse inchangées,

$$P_{tot}(E)-P_{tot}(S)=\rho g(Z_E-Z_S)=\rho g\Delta Z_{tu}.$$

En divisant la puissance donnée par $D_V$, on obtient

$$\frac{P_u}{D_V}=\rho g\Delta Z_{tu}-\frac{\rho K V^2}{2}.$$

On élimine $\Delta Z_{tu}$ et on utilise $V=4D_V/(\pi d^2)$.

$$\boxed{P_{tot}(E) - P_{tot}(S) = \frac{P_u}{D_V} + \frac{\rho K V^{2}}{2} = \frac{P_u}{D_V} + \frac{8\rho K D_V^{2}}{\pi^{2} d^{4}}}$$

### Q28
> [!INDICATION]
> Pour chaque tronçon sans machine, appliquer la définition de $f$ à la longueur correspondante. Dans quel sens la pression totale décroît-elle ?

#### Solution
Le long d'un tronçon de longueur $L$ sans machine, la pression totale diminue. La perte positive vaut $|\Delta P_{tot}|=f\rho V^2 L/(2d)$. Avec $V=4D_V/(\pi d^2)$, on obtient

$$\boxed{P_{tot}(A)-P_{tot}(E) = \frac{f\rho V^{2}l_{AE}}{2d} = \frac{8f\rho l_{AE}D_V^{2}}{\pi^{2}d^{5}}}$$

$$\boxed{P_{tot}(S)-P_{tot}(B) = \frac{f\rho V^{2}l_{SB}}{2d} = \frac{8f\rho l_{SB}D_V^{2}}{\pi^{2}d^{5}}}$$

On note $l_{AE}$ et $l_{SB}$ les longueurs des deux tronçons, avec $l_{AE}+l_{SB}=l$.

### Q29
> [!INDICATION]
> Décomposer la chute entre A et B en trois différences de pression totale. Utiliser Q23 pour leur somme, puis isoler $P_u$.

#### Solution
En négligeant les variations de pression statique et de vitesse entre A et B, on a $P_{tot}(A)-P_{tot}(B)=\rho g(Z_{rou}-Z_{mor})$. Par Q27 et Q28, cette chute est la somme des pertes dans les deux tronçons et de la chute dans la turbine.

$$\rho g(Z_{rou}-Z_{mor}) = \frac{f\rho V^{2}l}{2d} + \frac{P_u}{D_V} + \frac{\rho K V^{2}}{2}$$

En remplaçant $V$ par $D_V/S$, on obtient la puissance demandée.

$$\boxed{P_u = D_V\left[\rho g(Z_{rou}-Z_{mor}) - \frac{\rho D_V^{2}}{2S^{2}}\left(K + \frac{fl}{d}\right)\right]}$$

> [!METHODE]
> Bilan de pression totale par morceaux (tronçons de conduite + machine) : c'est la généralisation de Bernoulli avec pertes de charge et machine. Toujours exprimer $V$ en fonction de $D_V$ et de $S$ à la fin.

### Q30
> [!INDICATION]
> $P_u(D_V)$ est de la forme $aD_V - bD_V^{3}$ : dériver et annuler. Exprimer $D_{V,opt}$ avec $S$, $g\Delta Z$, $K+fl/d$.

> [!INDICATION]
> Étudier le signe de la dérivée pour les débits positifs. Utiliser ensuite l'équation vérifiée au maximum pour simplifier le terme cubique.

#### Solution
Posons $\Delta Z=Z_{rou}-Z_{mor}=423\ \text{m}$ et $C=K+fl/d$. Alors $P_u(D_V)=\rho g\Delta Z\,D_V-\frac{\rho C}{2S^2}D_V^3$. Sa dérivée vaut

$$\frac{\mathrm dP_u}{\mathrm dD_V}=\rho g\Delta Z-\frac{3\rho C}{2S^2}D_V^2.$$

Pour $D_V\geq 0$, elle passe du signe positif au signe négatif en son unique zéro. La puissance y est maximale.

$$\boxed{D_{V,\text{opt}} = S\sqrt{\frac{2g\Delta Z}{3(K+fl/d)}}}$$

Avec $S=\pi d^2/4\approx 7{,}07\ \text{m}^2$, $f=0{,}015$ et $K=400$, on a $C=400+1000=1400$.

$$\boxed{D_{V,\text{opt}}\approx 9{,}93\ \text{m}^3/\text{s}}$$

À l'optimum, l'annulation de la dérivée implique que le terme de pertes vaut le tiers du terme moteur. Ainsi,

$$\boxed{P_{u,\max}=\frac{2}{3}\rho g\Delta Z\,D_{V,\text{opt}}\approx 30\ \text{MW}}$$

> [!METHODE]
> Maximiser $P = aQ - bQ^{3}$ (débit $Q$) : le maximum est atteint quand la perte (terme en $Q^{3}$) vaut le tiers de la puissance motrice totale ; $P_{max} = \frac{2}{3}aQ_{opt}$.

### Q31
> [!INDICATION]
> Remplacer le débit de Q26 par celui de Q30. Quelle part du déficit annuel est compensée ?

#### Solution
L'apport annuel du pipeline vaut désormais $D_{V,\text{opt}}T_{an}\approx 3{,}13\times10^8\ \text{m}^3$. D'après le bilan de Q26,

$$\boxed{\Delta h=\frac{D_{V,\text{opt}}T_{an}}{S_{\text{mer}}}-1\ \text{m}\approx -0{,}51\ \text{m en un an}}$$

Au maximum de puissance, le pipeline ne compense qu'environ la moitié du déficit annuel. **Le niveau continuerait de baisser**, environ deux fois moins vite qu'actuellement.

#### Compléments de cours — Problème 1, partie III (énergétique des écoulements)

**Premier principe en système ouvert.** Pour un système ouvert en régime stationnaire, par unité de masse traversant entre l'entrée (1) et la sortie (2) : $\Delta h + \Delta e_c + \Delta e_p = w_u + q$, où $h$ est l'enthalpie massique, $e_c = v^{2}/2$, $e_p = gz$.

On note $w_u$ le travail massique utile reçu (négatif pour une turbine) et $q$ le transfert thermique massique reçu.

**Bernoulli et pression totale.** En écoulement stationnaire incompressible, adiabatique et réversible sans machine : $h = u + p/\rho$ avec $\Delta u = 0$, d'où $\Delta(p + \rho v^{2}/2 + \rho gz) = 0$.

La pression totale $P_{tot} = p + \rho v^{2}/2 + \rho gz$ est l'énergie mécanique par unité de volume ; elle se conserve le long d'une ligne de courant en l'absence de pertes.

**Pertes de charge.** Dans une conduite sans machine où les frottements dissipent de l'énergie, $P_{tot}$ diminue : $\Delta P_{tot} = -f\frac{l}{d}\frac{\rho V^{2}}{2}$ (loi de Darcy-Weisbach), avec le coefficient de friction $f$ lu sur le diagramme de Moody en fonction de $Re = \rho Vd/\eta$ et de la rugosité relative $\varepsilon/d$. En régime très turbulent rugueux, $f$ devient constant à la précision du diagramme.

**Turbine et puissance maximale.** Avec une machine, $P_{tot}$ varie aussi par échange de travail : entre deux points, $P_{tot,amont} - P_{tot,aval} = \rho(-w_u) + \text{pertes}$. Pour une turbine de hauteur manométrique $\Delta Z_{tu}$ et de perte interne $KV^{2}/2$ : $P_u = \rho g D_V(\Delta Z_{tu} - KV^{2}/(2g))$.

Pour un écoulement gravitaire à dénivelé $\Delta Z$ fixé, la puissance $P_u(D_V) = \rho g\Delta Z\, D_V - \frac{\rho D_V^{3}}{2S^{2}}(K + fl/d)$ est maximale pour $D_V = S\sqrt{2g\Delta Z/(3(K+fl/d))}$ et vaut alors $\frac{2}{3}\rho g\Delta Z D_{V,opt}$.

## Problème 2, partie I — Généralités (Q32–Q33)

Cette partie courte lit les spécifications techniques du four (document 2) pour en extraire les dimensions de la cavité et la longueur d'onde de fonctionnement. **Rappel de cours** : relation $\lambda = c/f$ entre longueur d'onde, célérité et fréquence, et propagation des incertitudes au premier ordre $\Delta\lambda/\lambda \simeq \Delta f/f$.

### Q32
> [!INDICATION]
> Repérer la ligne consacrée à la cavité dans le document 2. Dans quel ordre les trois dimensions y figurent-elles ?

#### Solution
L'ordre du document 2 est largeur, hauteur puis profondeur. Dans l'ordre des axes demandé, on trouve

$$
\boxed{\begin{aligned}
d_x &= 373\ \text{mm},\\
d_y &= 370\ \text{mm},\\
d_z &= 233\ \text{mm}.
\end{aligned}}
$$

### Q33
> [!INDICATION]
> Convertir les mégahertz en hertz avant de calculer $\lambda=c/f$. Comment varie la longueur d'onde lorsque la fréquence atteint les deux bornes de son intervalle ?

#### Solution
La fréquence indiquée dans le document 2 vaut $f=(2\,450\pm 50)\ \text{MHz}$. Pour la valeur centrale,

$$\lambda=\frac{c}{f}=\frac{3{,}00\times10^8}{2{,}450\times10^9}\ \text{m}\approx 12{,}24\ \text{cm}.$$

Au premier ordre, $\Delta\lambda\simeq\lambda\,\Delta f/f\approx0{,}25\ \text{cm}$. Les fréquences extrêmes de 2,40 et 2,50 GHz donnent respectivement 12,50 et 12,00 cm. En arrondissant l'incertitude par excès, on obtient

$$\boxed{\lambda = (12{,}2 \pm 0{,}3)\ \text{cm}}$$

## Problème 2, partie II — La porte (Q34–Q38)

La porte du four contient une grille métallique percée d'ouvertures régulièrement espacées, modélisée par un réseau 1D de pas $a$. On étudie la direction des micro-ondes réfléchies (Q36–Q37), puis le passage de la lumière visible (Q38). **Rappel de cours** : condition d'interférences constructives pour un réseau $a(\sin i' + \sin i) = \nu\lambda$ (angles orientés) ; ordre de grandeur des longueurs d'onde (visible ~0,5 µm, micro-onde ~12 cm).

### Q34
> [!INDICATION]
> Dans quel domaine de fréquences mesure-t-on habituellement l'indice d'un verre ? Quelle propriété du milieu faut-il évoquer ici ?

#### Solution
Dans le visible, pour un verre ordinaire,

$$\boxed{n_{\text{verre}}\approx 1{,}5}$$

Le verre est **dispersif**. Son indice dépend de la fréquence et peut donc être différent à $2{,}45\ \text{GHz}$, même pour un verre de composition inchangée.

### Q35
> [!INDICATION]
> Indice du vide ?

#### Solution
$$\boxed{n = 1}$$

### Q36
> [!INDICATION]
> Projeter le segment joignant deux fentes successives sur chacune des directions de propagation de la figure 13. Pour le trajet émergent, le point de départ se déplace et le plan d'arrivée est fixe.

#### Solution
Soient $A$ et $B$ deux fentes telles que $\overrightarrow{AB}=a\vec e_x$. D'après les angles orientés de la figure 13, les projections sur $Ox$ des vecteurs unitaires de propagation incident et réfléchi sont respectivement $\sin i$ et $-\sin i'$.

De $A$ à $B$, le trajet depuis un même plan d'onde incident augmente algébriquement de $a\sin i$. Le trajet restant jusqu'à un même plan d'onde émergent varie de $-a(-\sin i')$. La différence de marche totale vaut donc $\delta=a\sin i+a\sin i'$.

Pour des interférences constructives, le déphasage $2\pi\delta/\lambda$ doit être un multiple entier de $2\pi$. Ainsi,

$$\boxed{a(\sin i'+\sin i)=\nu\lambda,\qquad \nu\in\mathbb Z}$$

### Q37
> [!INDICATION]
> Sur une même rangée de la photographie, mesurer la distance entre les centres de deux trous éloignés et compter les intervalles correspondants.

> [!INDICATION]
> Majorer la somme des sinus en valeur absolue. Quels entiers restent compatibles avec cette borne ?

#### Solution
Sur une rangée du document 3, la distance entre le premier et le sixième centre est voisine de 10 mm d'après la règle. Ces cinq intervalles donnent **un pas $a\approx 2{,}0\ \text{mm}$**.

Chaque sinus est compris entre $-1$ et $1$. La borne supérieure, atteinte à la limite des incidences rasantes de même signe, vaut

$$\max_{i,i'}\left|\frac{a}{\lambda}(\sin i'+\sin i)\right|=\frac{2a}{\lambda}\approx \frac{4{,}0\times10^{-3}}{0{,}122}\approx 3{,}3\times10^{-2}.$$

Le seul entier admissible est donc $\nu=0$. On a $\sin i'=-\sin i$, d'où, pour les angles de la figure 13,

$$\boxed{i'=-i}$$

La grille donne une **réflexion spéculaire**, comme une paroi métallique plane. La relation du réseau fixe la direction des ondes réfléchies. À elle seule, elle ne prouve pas que la puissance transmise est nulle.

> [!PIEGE]
> La borne $2a/\lambda$ porte sur la valeur absolue de l'ordre $\nu$. Le pas se mesure de centre à centre et diffère du diamètre d'un trou.

### Q38
> [!INDICATION]
> La diffraction dans le visible dépend de la largeur d'une ouverture. La comparer à une longueur d'onde typique du visible.

#### Solution
Les ouvertures de la grille réelle ont un diamètre $b$ de l'ordre du millimètre. Pour une longueur d'onde visible de $0{,}5\ \mu\text{m}$, on obtient

$$\frac{b}{\lambda_{\text{vis}}}\sim\frac{10^{-3}}{5\times10^{-7}}\sim 2\,000.$$

Les ouvertures sont donc grandes devant la longueur d'onde. La diffraction est faible et **la lumière visible traverse les trous**, ce qui permet de voir l'intérieur du four.

#### Compléments de cours — Problème 2, partie II (réseau et filtrage spatial)

**Condition d'accord d'un réseau.** Pour un réseau de pas $a$ éclairé en incidence orientée $i$, les ondes diffractées dans la direction orientée $i'$ interfèrent constructivement si $a(\sin i' + \sin i) = \nu\lambda$, $\nu \in \mathbb{Z}$ (angles orientés, convention de la figure 13). Les ordres observés vérifient $|\nu| \leq 2a/\lambda$.

**Effet de la grille.** Pour les micro-ondes, le pas de 2 mm est petit devant la longueur d'onde de 12,2 cm. Seul l'ordre réfléchi $\nu=0$ se propage, dans la direction spéculaire. Pour la lumière visible, c'est le diamètre des ouvertures qu'il faut comparer à la longueur d'onde.

## Problème 2, partie III — Confinement des ondes électromagnétiques dans le four (Q39–Q45)

Cette partie justifie le confinement des ondes dans la cavité métallique : équations de Maxwell (Q39), équation de d'Alembert (Q40), forme de l'onde stationnaire entre deux plans conducteurs (Q41–Q43), modes propres tridimensionnels de la cavité (Q44), et limites de l'interprétation de l'image thermique (Q45). **Rappel de cours** : équations de Maxwell dans le vide ; identité $\operatorname{rot}\operatorname{rot} = \overrightarrow{\operatorname{grad}}\operatorname{div} - \Delta$ ; à la surface d'un conducteur parfait, la composante tangentielle de $\vec{E}$ est nulle ; modes propres d'une cavité parallélépipédique : $1/\lambda^{2} = \frac{m^{2}}{4d_x^{2}} + \frac{p^{2}}{4d_y^{2}} + \frac{q^{2}}{4d_z^{2}}$.

### Q39
> [!INDICATION]
> Écrire les quatre équations de Maxwell avec densité de charges $\rho_e$ et densité de courant $\vec{j}$ (Maxwell-Gauss, Maxwell-flux, Maxwell-Faraday, Maxwell-Ampère).

#### Solution
$$\boxed{\operatorname{div}\vec{E} = \frac{\rho_e}{\varepsilon_0}}$$

$$\boxed{\operatorname{div}\vec{B} = 0}$$

$$\boxed{\operatorname{rot}\vec{E} = -\frac{\partial\vec{B}}{\partial t}}$$

$$\boxed{\operatorname{rot}\vec{B} = \mu_0\vec{j} + \mu_0\varepsilon_0\frac{\partial\vec{E}}{\partial t}}$$

### Q40
> [!INDICATION]
> Sans charges ni courants, $\operatorname{div}\vec{E} = 0$. Appliquer $\operatorname{rot}$ à Maxwell-Faraday, utiliser Maxwell-Ampère, et l'identité $\operatorname{rot}\operatorname{rot}\vec{E} = \overrightarrow{\operatorname{grad}}(\operatorname{div}\vec{E}) - \Delta\vec{E}$.

#### Solution
Dans le vide sans sources, $\operatorname{div}\vec E=0$. L'identité du double rotationnel, puis les lois de Maxwell-Faraday et de Maxwell-Ampère donnent successivement

$$
\begin{aligned}
-\Delta\vec E &= \operatorname{rot}\operatorname{rot}\vec E\\
&= -\frac{\partial}{\partial t}(\operatorname{rot}\vec B)\\
&= -\mu_0\varepsilon_0\frac{\partial^2\vec E}{\partial t^2}.
\end{aligned}
$$

On utilise enfin $\mu_0\varepsilon_0=1/c^2$.

$$\boxed{\Delta\vec{E} - \frac{1}{c^{2}}\frac{\partial^{2}\vec{E}}{\partial t^{2}} = \vec{0}}$$

C'est l'**équation de d'Alembert** tridimensionnelle.

### Q41
> [!INDICATION]
> Lire la forme proposée $\vec{E} = E_0\cos(kx-\varphi)\cos(\omega t)\vec{e_z}$ : dépendance spatiale, direction de $\vec{E}$ par rapport à $\vec{u_x}$, structure temporelle (produit de deux cosinus).

#### Solution
L'onde est : **plane** (amplitude uniforme dans les plans $x = cte$), **transverse** ( $\vec{E} \perp \vec{u_x}$ ), **polarisée rectilignement** (direction fixe $\vec{e_z}$ ), **stationnaire** et **monochromatique** (nœuds et ventres fixes, une seule pulsation $\omega$).

### Q42
> [!INDICATION]
> Quelle composante du champ est tangente aux parois métalliques ? Traduire sa continuité en deux conditions aux limites.

> [!INDICATION]
> Déterminer d'abord la phase sur la paroi de gauche. Sur la paroi de droite, utiliser les zéros de la fonction sinus.

#### Solution
Le champ porté par $\vec e_z$ est tangent aux deux parois. Par continuité avec le champ nul dans le métal, il s'annule en $x=0$ et en $x=d_x$ à tout instant.

En $x=0$, $\cos\varphi=0$ impose $\varphi=\pi/2$ pour la plus petite valeur positive. En $x=d_x$, on obtient $\sin(kd_x)=0$. On choisit $k>0$ pour numéroter les modes.

$$
\boxed{\begin{aligned}
\varphi &= \frac{\pi}{2},\\
k &= \frac{n\pi}{d_x},\quad n\in\mathbb N^*.
\end{aligned}}
$$

( $n = 0$ donnerait $\vec{E} = \vec{0}$, exclu.) D'où $\vec{E} = E_0\sin(n\pi x/d_x)\cos(\omega t)\,\vec{e_z}$.

> [!PIEGE]
> $n$ est un entier **strictement positif** : $n=0$ est exclu (champ nul), et les valeurs négatives redonnent le même mode au signe près.

### Q43
> [!INDICATION]
> Tracer $E(x) \propto \sin(n\pi x/d_x)$ pour $n = 1, 2, 3$ entre les nœuds $x=0$ et $x=d_x$.

> [!INDICATION]
> Deux analogies possibles avec d'autres domaines de la physique (ondes stationnaires) ?

#### Solution
À $t=0$, on trace les profils $E_z/E_0=\sin(n\pi x/d_x)$ sur le même intervalle. Les points (·) représentent le fondamental, les cercles (o) l'harmonique de rang 2 et les croix (x) celui de rang 3. Un disque plein (●) indique des tracés confondus à la précision du schéma.

```text
    Ez / E0
 +1 │       xxxx●oooooo    ···············          xxxxx       │
    │     xx ooo xx   ·●●●·               ·····   xx     xx     │
    │    x oo     ·●··    oo                   ··●·        x    │
    │   x o    ···  x       o                   x  ···      x   │
    │  xoo ····      x       oo                x      ····   x  │
    │ xo ··           x        o              x           ··  x │
    │●●··              x        oo           x              ···●│
  0 ●─────────┼─────────x─────────o─────────x─────────┼─────────● → x/dx
    │                    x         oo      x                  oo│
    │                     x          o    x                  o  │
    │                      x          oo x                 oo   │
    │                       x           ●                 o     │
    │                        x         x oo             oo      │
    │                         xx     xx    ooo       ooo        │
 −1 │                           xxxxx         ooooooo           │
    0        1/6       1/3       1/2       2/3       5/6        1
```

En plus des deux extrémités, le deuxième mode a un nœud en $d_x/2$, le troisième en $d_x/3$ et $2d_x/3$. Le champ change de signe à chaque nœud intérieur.

**Analogies** : modes propres d'une **corde vibrante fixée à ses deux extrémités** (corde de Melde) ; modes propres du déplacement de l'air dans un **tuyau sonore fermé aux deux extrémités**.

### Q44
> [!INDICATION]
> Suivre les deux arêtes repérées par $x$ et $y$ sur la figure 15. Combien de lobes compte-t-on dans chaque direction ?

> [!INDICATION]
> Le tableau n'est pas exhaustif. Pour les deux indices lus, comment évolue la fréquence avec $q$ ? Comparer les fréquences successives à l'intervalle de Q33.

#### Solution
Sur la figure 15, on compte quatre ventres parallèlement à l'arête marquée $x$ et trois parallèlement à celle marquée $y$. Chaque ventre correspond à une demi-période spatiale dans la direction considérée. Ainsi,

$$\boxed{(m,p)=(4,3)}$$

Cette paire ne figure pas dans le tableau, qui ne donne que quelques exemples. À altitude fixée, on ne lit pas $q$. Avec les dimensions de Q32, la fréquence

$$f_q=\frac{c}{2}\sqrt{\left(\frac{4}{d_x}\right)^2+\left(\frac{3}{d_y}\right)^2+\left(\frac{q}{d_z}\right)^2}$$

croît strictement avec l'entier positif $q$. Or $f_2\approx 2{,}393\ \text{GHz}$ et $f_3\approx 2{,}792\ \text{GHz}$. Tout l'intervalle de fonctionnement $[2{,}400\,;\,2{,}500]\ \text{GHz}$ est entre ces deux valeurs.

**Aucun entier $q$ ne convient.** La figure représente une configuration de mode de cavité qui ne résonne pas dans la plage de fréquences du four étudié.

> [!PIEGE]
> Garder assez de chiffres avant de comparer les fréquences. À un chiffre après la virgule, $f_2$ semblerait coïncider avec la borne inférieure.

### Q45
> [!INDICATION]
> L'espacement des nœuds mesuré suivant $x$ donne-t-il accès aux trois termes de la relation de Q44 ?

> [!INDICATION]
> Quelle grandeur liée au champ chauffe l'eau ? Envisager aussi la contribution de plusieurs modes proches en fréquence.

#### Solution
Pour une onde stationnaire sinusoïdale unidimensionnelle, **deux nœuds successifs sont distants de $\lambda/2$**. La distance entre un nœud et le ventre voisin vaut **$\lambda/4$**.

Dans la cavité, même pour un mode unique, les espacements entre nœuds suivant $x$ et $y$ sont $d_x/m$ et $d_y/p$. La longueur d'onde dépend aussi de $q$, inaccessible sur une seule coupe horizontale.

Plusieurs modes du tableau sont proches de la fréquence de fonctionnement et peuvent contribuer au champ total. L'échauffement dépend de $\langle|\vec E_{\text{total}}|^2\rangle_t$ et la diffusion thermique peut brouiller les contours. Les taches irrégulières de la figure 16 ne fournissent donc pas un espacement unique permettant de déduire $\lambda$.

#### Compléments de cours — Problème 2, partie III (ondes dans une cavité)

**Équations de Maxwell dans le vide et équation de d'Alembert.** Sans charges ni courants, $\operatorname{div}\vec{E} = 0$, $\operatorname{div}\vec{B} = 0$, $\operatorname{rot}\vec{E} = -\partial\vec{B}/\partial t$, $\operatorname{rot}\vec{B} = \mu_0\varepsilon_0\partial\vec{E}/\partial t$.

On en déduit $\Delta\vec{E} - \frac{1}{c^{2}}\frac{\partial^{2}\vec{E}}{\partial t^{2}} = \vec{0}$ (d'Alembert), idem pour $\vec{B}$, avec $c = 1/\sqrt{\mu_0\varepsilon_0}$.

**Ondes stationnaires entre deux plans conducteurs parfaits.** La composante tangentielle de $\vec{E}$ s'annule sur les plans métalliques ($x=0$ et $x=d_x$).

Pour $\vec{E} = E_0\cos(kx-\varphi)\cos(\omega t)\vec{e_z}$, on obtient $\varphi = \pi/2$ et $k = n\pi/d_x$ ( $n \in \mathbb{N}^{*}$ ).

On a donc $\vec{E} = E_0\sin(n\pi x/d_x)\cos(\omega t)\vec{e_z}$ : $n$ ventres, des nœuds aux parois. Analogie : corde fixée aux deux extrémités, tuyau sonore.

**Modes propres d'une cavité parallélépipédique.** Les conditions aux limites portent sur les composantes tangentielles du champ électrique. Par exemple, $E_z$ s'annule sur les parois normales à $x$ et à $y$, ce qui impose les facteurs $\sin(m\pi x/d_x)$ et $\sin(p\pi y/d_y)$ pour un mode. Pour les triplets d'entiers strictement positifs considérés dans le sujet, la fréquence vaut $f=c/\lambda$, avec

$$\frac{1}{\lambda^{2}} = \frac{m^{2}}{4d_x^{2}} + \frac{p^{2}}{4d_y^{2}} + \frac{q^{2}}{4d_z^{2}}$$

La proximité d'une fréquence propre avec celle de la source rend une résonance possible. L'excitation effective du mode dépend aussi de la manière dont la source alimente la cavité.

## Problème 2, partie IV — Pénétration de l'onde dans le métal (Q46–Q50)

Dans cette dernière partie, l'onde pénètre en réalité dans le métal sur une épaisseur très faible (effet de peau). Après la définition de l'ARQS (Q46), on établit la forme amortie du champ (Q47), la profondeur de peau $\delta$ (Q48), le vecteur de Poynting moyen (Q49), et le facteur d'atténuation à travers les 2 mm de paroi (Q50).

**Rappel de cours.** En ARQS magnétique dans le conducteur, $\Delta\vec E=\mu_0\gamma\,\partial\vec E/\partial t$. Pour les champs réels, le vecteur de Poynting vaut $\vec R=\vec E\times\vec B/\mu_0$. Pour obtenir le flux moyen, on calcule la moyenne de ce produit sur une période.

### Q46
> [!INDICATION]
> Comparer la durée de propagation des interactions à la durée caractéristique des variations. Dans Maxwell-Ampère, quels courants faut-il comparer pour le métal ?

#### Solution
Dans l'**approximation des régimes quasi-stationnaires**, le temps de propagation des interactions à l'échelle $L$ du système est négligeable devant la durée caractéristique des variations. Pour un régime sinusoïdal, on demande $L/c\ll 1/f$.

Dans le métal, l'ARQS magnétique conduit à négliger la densité de courant de déplacement $\varepsilon_0\partial\vec E/\partial t$ devant celle de conduction $\vec j=\gamma\vec E$. Le rapport de leurs amplitudes vaut

$$\frac{\varepsilon_0\omega}{\gamma}=\frac{2\pi f\varepsilon_0}{\gamma}\approx 3{,}6\times10^{-9}\ll 1.$$

Cette approximation locale reste compatible avec l'atténuation et le déphasage du champ dans le métal. Elle ne s'applique pas à l'ensemble de la cavité vide, dont les dimensions dépassent la longueur d'onde.

### Q47
> [!INDICATION]
> Repérer le signe de $x$ dans le métal sur la figure 17. Développer $ikx$ avec $k=k'-ik''$, puis suivre un point de phase constante.

#### Solution
Avec le signe de l'énoncé et $k=k'-ik''$, on a

$$\exp[i(\omega t+kx)]=\exp(k''x)\exp[i(\omega t+k'x)].$$

La partie réelle du champ est donc

$$\boxed{\vec E(M,t)=E_0\,e^{k''x}\cos(\omega t+k'x)\,\vec e_z}$$

D'après la figure 17, le métal occupe $x<0$. L'amplitude décroît comme $e^{-k''|x|}$ lorsqu'on s'enfonce dans la paroi. À phase constante, $\mathrm dx/\mathrm dt=-\omega/k'<0$. L'onde se propage donc vers les $x$ décroissants en s'atténuant.

### Q48
> [!INDICATION]
> Développer $(k'-ik'')^2$ et identifier les parties réelle et imaginaire de la relation de dispersion fournie.

> [!INDICATION]
> Utiliser la positivité des deux nombres et faire apparaître la distance $\delta$ définie dans l'énoncé.

#### Solution
En développant $k^2=(k'-ik'')^2$ et en identifiant les parties réelle et imaginaire de $k^2=-i\mu_0\gamma\omega$, on obtient

$$
\begin{aligned}
(k')^2-(k'')^2&=0,\\
2k'k''&=\mu_0\gamma\omega.
\end{aligned}
$$

Les deux réels sont positifs, donc ils sont égaux. Avec $\delta=\sqrt{2/(\mu_0\gamma\omega)}$, on trouve

$$\boxed{k'=k''=\frac{1}{\delta}}$$

Application numérique ( $\omega = 2\pi \times 2{,}450\times10^{9} = 1{,}54\times10^{10}\ \text{rad/s}$ ) :

$$\delta = \sqrt{\frac{2}{4\pi\times10^{-7} \times 38{,}0\times10^{6} \times 1{,}54\times10^{10}}} = \sqrt{\frac{2}{7{,}35\times10^{11}}}$$

$$\boxed{\delta\approx 1{,}65\times10^{-6}\ \text{m}\approx 1{,}65\ \mu\text{m}}$$

On en déduit $k'=k''\approx 6{,}06\times 10^5\ \text{m}^{-1}$.

> [!PIEGE]
> Avec la convention $\exp(i\omega t)$, la dérivée temporelle multiplie par $+i\omega$. Le signe négatif de $k^2$ dans la relation $-k^2=i\mu_0\gamma\omega$ vient de la dérivée seconde en espace.

### Q49
> [!INDICATION]
> Déterminer le sens de $\vec e_z\times\vec e_y$. Avec les champs réels, développer le produit avant de moyenner les termes en $\cos^2$ et en $\cos\sin$.

#### Solution
Posons $\theta=\omega t+k'x$. Comme $\vec e_z\times\vec e_y=-\vec e_x$, le produit $\vec R=\vec E\times\vec B/\mu_0$ des champs réels donne

$$
\boxed{\vec R(M,t)=-\frac{E_0^2 e^{2k''x}}{\mu_0\omega}
\left(k'\cos^2\theta+k''\sin\theta\cos\theta\right)\vec e_x}
$$

Sur une période, $\langle\cos^2\theta\rangle_t=1/2$ et $\langle\sin\theta\cos\theta\rangle_t=0$. Avec $k'=k''=1/\delta$, il reste

$$\boxed{\langle\vec R\rangle_t=-\frac{E_0^2}{2\mu_0\omega\delta}\,e^{2x/\delta}\,\vec e_x}$$

L'énergie est transportée en moyenne vers l'intérieur du métal, dans le sens des $x$ décroissants.

### Q50
> [!INDICATION]
> Quelle est l'abscisse de la face extérieure pour une paroi d'épaisseur $e$ ? Former le rapport des normes des vecteurs moyens sur les deux faces.

> [!INDICATION]
> Comparer l'exposant à $-2\,000$. Pour estimer un ordre de grandeur du flux surfacique intérieur, utiliser la puissance et les dimensions du document 2.

#### Solution
La face extérieure est en $x=-e$, avec $e=2{,}00\ \text{mm}$. En notant $I(x)=\|\langle\vec R(x)\rangle_t\|$, la fraction de puissance subsistant après traversée du métal dans le modèle de Q49 vaut

$$\boxed{\frac{I(-e)}{I(0)}=\exp\left(-\frac{2e}{\delta}\right)}$$

Avec la valeur non arrondie de $\delta$, on trouve $2e/\delta\approx 2\,425$. À la fréquence nominale, cela correspond à un rapport d'environ $7\times10^{-1054}$, bien inférieur à $\exp(-2\,000)\approx 3\times10^{-869}$.

On peut aussi estimer le logarithme décimal de ce rapport, $-2e/(\delta\ln 10)\approx -1\,053$. Une faible variation de $\delta$ modifie fortement les derniers chiffres de l'exposant, sans changer la conclusion.

Pour fixer l'ordre de grandeur, répartir les $1{,}40\ \text{kW}$ absorbés par le four sur une face d'aire $d_y d_z$ donnerait environ $1{,}6\times10^4\ \text{W/m}^2$. Même à cette échelle, la contribution à travers la paroi pleine est **négligeable devant les $10{,}0\ \text{W/m}^2$ de l'énoncé**. Ce calcul ne permet pas de conclure sur les fuites éventuelles par la porte ou les joints.

#### Compléments de cours — Problème 2, partie IV (effet de peau)

**ARQS dans un conducteur.** Si $\omega \ll \gamma/\varepsilon_0$, le courant de déplacement est négligeable : Maxwell-Ampère devient $\operatorname{rot}\vec{B} = \mu_0\gamma\vec{E}$, et l'équation de propagation du champ dans le métal s'écrit $\Delta\vec{E} = \mu_0\gamma\frac{\partial\vec{E}}{\partial t}$ (équation de diffusion). Pour une onde $\exp[i(\omega t + kx)]$, la relation de dispersion est $k^{2} = -i\mu_0\gamma\omega$.

**Profondeur de peau.** Avec $k = k' - ik''$ : $k' = k'' = 1/\delta$, $\delta = \sqrt{2/(\mu_0\gamma\omega)}$, et le champ réel vaut $\vec{E} = E_0 e^{x/\delta}\cos(\omega t + x/\delta)\vec{e_z}$ : l'onde pénètre dans le métal en étant atténuée sur l'échelle $\delta$ (effet de peau).

Dans le métal, $x<0$. Ici $\delta \approx 1{,}65\ \mu$m à 2,45 GHz dans l'aluminium ( $\gamma = 38{,}0\times10^{6}\ \text{S/m}$ ).

**Vecteur de Poynting et blindage.** À la profondeur $s=-x$, la norme du vecteur de Poynting moyen décroît comme $\exp(-2s/\delta)$. L'amplitude du champ décroît comme $\exp(-s/\delta)$. Le facteur 2 dans l'exposant de la puissance vient du produit des deux champs.

## Bilan

**Méthodes à retenir** :

- **Bilans sur un volume de contrôle** (Q1–Q3, Q26, Q31) : convertir tous les termes en volumes sur un an (m³) avant de diviser par la surface ; un bilan bien posé donne directement la hauteur de baisse ou de remontée.
- **Modèle cinétique de l'interface liquide-vapeur** (Q4–Q11) : fraction 1/6 des molécules vers le bas, flux $\frac{1}{6}n_V m u$, gaz parfait $p_V = n_V k_B T$, $m/k_B = M/R$ ; à l'équilibre $j_L = \frac{p_S}{2}\sqrt{M/(3RT)}$, hors équilibre $j_T = \frac{p_S-p_V}{2}\sqrt{M/(3RT)}$.
- **Poiseuille** (Q12–Q19) : bilan de quantité de mouvement sur un cylindre de fluide, $v(R)=0$ → profil parabolique ; $D_V = \frac{SR^{2}}{8\eta l}\Delta P$ ; $R_{hyd} = \frac{8\eta l}{\pi R^{4}} \propto R^{-4}$ ; validité testée par $Re = \rho Vd/\eta$ (ici $Re \sim 10^{10}$ : laminaire non applicable).
- **Énergétique des écoulements** (Q20–Q31). Le premier principe en régime stationnaire donne $\Delta h+\Delta e_c+\Delta e_p=w_u+q$. Sans machine, la pression totale se conserve sous les hypothèses de Q21. Les frottements dans une conduite provoquent une chute $f(l/d)\rho V^2/2$.

  Pour la turbine, additionner les chutes de pression sur les trois tronçons. La puissance $P_u=D_V[\rho g\Delta Z-\rho D_V^2(K+fl/d)/(2S^2)]$ est maximale à $D_{V,\text{opt}}=S\sqrt{2g\Delta Z/(3(K+fl/d))}$ et vaut alors $\frac{2}{3}\rho g\Delta Z D_{V,\text{opt}}$.
- **Réseau et confinement d'ondes** (Q36–Q45). La condition $a(\sin i'+\sin i)=\nu\lambda$ n'autorise que la réflexion spéculaire pour $2a<\lambda$. Dans le vide sans sources, les équations de Maxwell conduisent à l'équation de d'Alembert. Entre les parois, l'annulation du champ tangentiel impose $\varphi=\pi/2$ et $k=n\pi/d_x$.

  En trois dimensions, utiliser $1/\lambda^2=m^2/(4d_x^2)+p^2/(4d_y^2)+q^2/(4d_z^2)$ et comparer les fréquences propres à la plage de fonctionnement du four.
- **Effet de peau** (Q46–Q50). Dans le métal, $\omega\varepsilon_0\ll\gamma$ et $k^2=-i\mu_0\gamma\omega$. On trouve $k'=k''=1/\delta$ avec $\delta\approx 1{,}65\ \mu\text{m}$. La puissance transmise à la profondeur $-x$ décroît comme $e^{2x/\delta}$.

**Prérequis à revoir** : bilans de masse et d'énergie, gaz parfait et vapeur saturante, mécanique des fluides visqueux (Poiseuille, Reynolds, pertes de charge, Moody), thermodynamique des systèmes ouverts (Bernoulli, turbines), électromagnétisme (Maxwell, d'Alembert, ondes stationnaires, ARQS, effet de peau, Poynting).

**Questions classiques transposables à d'autres sujets** : Q2/Q26/Q31 (bilan volumique annuel), Q6–Q7 (flux cinétique à une interface), Q14–Q15 (Poiseuille par bilan de forces), Q16 (analogie résistance hydraulique/électrique), Q19 (validité du laminaire), Q21–Q23 (Bernoulli et pression totale), Q24–Q25 (Moody et Darcy-Weisbach), Q30 (optimisation $aQ - bQ^{3}$), Q36–Q37 (condition de réseau, ordres limités), Q42 (conditions aux limites d'un conducteur parfait), Q44 (modes d'une cavité), Q48 (profondeur de peau), Q50 (atténuation exponentielle).
