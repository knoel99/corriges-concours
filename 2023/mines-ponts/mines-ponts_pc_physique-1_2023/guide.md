# Mines-Ponts PC — Physique 1 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Première épreuve de Physique de la filière PC du concours Mines-Ponts 2023 (aussi proposée au concours Centrale-Supélec, cycle international) : 3 heures, calculatrice interdite, énoncé de 8 pages avec formulaire et données. **Toutes les applications numériques se font avec 1 chiffre significatif** — c'est une consigne de l'énoncé, à appliquer dès la première question. Le sujet, « Les sylphes », étudie les émissions lumineuses rouges produites entre 40 et 80 km d'altitude au-dessus des orages. Trois parties largement indépendantes, 24 questions :

- **Partie I — Observation des sylphes (Q1–Q12)** : spectre/couleur des sylphes et absorption par l'O2 à 762 nm (Q1–Q3), visibilité depuis le sol et ligne d'horizon (Q2), mécanique du vol orbital de l'ISS : Gauss, orbite circulaire, Kepler III, caméras embarquées (Q4–Q7), puis modèle barométrique de l'atmosphère avec gradient de température et pesanteur variable (Q8–Q12) ;
- **Partie II — Une atmosphère électrique (Q13–Q17)** : onde électromagnétique plane dans un plasma d'électrons sans collisions — force de Lorentz, conductivité complexe, dispersion, pulsation plasma et coupure (Q13–Q16), et lecture d'une carte d'échos radar HF (Q17) ;
- **Partie III — Formation avalancheuse (Q18–Q24)** : statistique des chocs et libre parcours moyen (Q18–Q20), ionisation du N2 par le champ local (Q21), électrons cosmiques relativistes (Q22–Q23), croissance de la cascade jusqu'à $n = 10^{11}$ m⁻³ (Q24).

**Notions du programme mobilisées** : optique/ondes (absorption atmosphérique), gravitation et mécanique du point (théorème de Gauss, satellite circulaire, lois de Kepler), statique des fluides et gaz parfait, électromagnétisme dans un plasma (équations de Maxwell, conductivité, relation de dispersion), probabilités/statistique des collisions (loi exponentielle), relativité restreinte (énergie de masse).

**Difficulté et gestion du temps** : 3 h pour 24 questions, soit environ 7 minutes par question en moyenne. Les questions rapides et sûres : Q4–Q6 (orbite), Q8 (H), Q10 (loi barométrique), Q13–Q16 (plasma, calculs directs), Q18–Q20 (loi exponentielle), Q22 (énergie de masse). Les questions qui demandent du recul : Q2 (géométrie de l'horizon), Q9 (décomposition et intégration), Q21 (bilan énergétique), Q24 (équation transcendante). **Questions à ne pas manquer** : Q2, Q5, Q8, Q15, Q16, Q19, Q21 — elles rapportent vite des points.

**Limite de la source** : extraction texte sans OCR ; les figures 1 à 7 sont des images sans texte. Pour les questions qui s'y appuient (Q1, Q3, Q7, Q17, Q24), la méthode est donnée et la réponse déductible du texte, la limite étant signalée.

## Partie I — Observation des sylphes

Cette partie enchaîne l'optique de l'observation (Q1–Q3), la géométrie de la visibilité depuis le sol (Q2), la mécanique orbitale de l'ISS (Q4–Q7) et un modèle d'atmosphère réaliste avec gradient thermique et pesanteur variable (Q8–Q12). **Rappels de cours** : théorème de Gauss pour une distribution à symétrie sphérique ($G(r) = GM/r^2$ à l'extérieur) ; satellite circulaire : la gravitation, perpendiculaire à la vitesse, ne travaille pas, donc la vitesse est constante, et $v^2/r = G(r)$ ; troisième loi de Kepler $T^2/a^3 = 4\pi^2/(GM)$ ; statique des fluides $\overrightarrow{\nabla}P = \rho\vec{g}$ ; gaz parfait $P = \rho RT/M$ ; loi barométrique isotherme $P = P_0 e^{-z/H}$ avec $H = RT_0/(Mg_0)$.

### Q1
> [!INDICATION]
> Lire la figure 2 dans le bon sens : à gauche le spectre émis par le sylphe (où est concentrée l'énergie ?), à droite le spectre transmis par l'atmosphère sur un trajet sol → 80 km (où la transmission s'effondre-t-elle ?).

> [!INDICATION]
> Pour l'observation depuis le sol : quelle espèce atmosphérique absorbe, et à quelle longueur d'onde précise ? Quels autres facteurs (durée, altitude) rendent l'observation difficile ?

#### Solution
Le spectre d'émission d'un sylphe (figure 2, gauche) est concentré dans le rouge : l'énergie est émise sous forme de raies intenses au-delà d'environ 600 nm (bandes du diazote N2), d'où la **couleur rouge** caractéristique. Le spectre de transmission (figure 2, droite) présente une bande d'absorption profonde et étroite centrée vers **762 nm**, la bande A du dioxygène O2 : la transmission y tombe pratiquement à zéro pour les deux taux d'humidité (20 % et 80 %). Or les sylphes émettent fortement à 762 nm : cette composante est absorbée par l'O2 de la basse atmosphère et ne parvient pas au sol. L'observation depuis la Terre est donc difficile : raie à 762 nm supprimée, sylphes très brefs (quelques centaines de ms), peu lumineux, situés à 40–80 km au-dessus d'orages lointains. (Figure en image : lecture qualitative.)

> [!METHODE]
> Spectre d'émission + spectre de transmission : la couleur observée depuis le sol est le produit des deux, pas seulement du spectre d'émission.

### Q2
> [!INDICATION]
> Commencer par évaluer d à partir de la géographie donnée (le Pic du Midi est au milieu des Pyrénées, qui s'étendent de Perpignan à Biarritz) : quelques degrés de longitude et de latitude vers les Alpes, cela fait quelle distance ?

> [!INDICATION]
> Schéma : cercle terrestre de rayon RT, observateur A au sol, Alpes en M à la distance d. La ligne d'horizon est la tangente en A. Quelle est l'altitude h de cette tangente au-dessus du sol au point M ? Penser à la corde et à la flèche. Hypothèse : d << RT.

> [!INDICATION]
> Comparer h aux altitudes du sujet : 40–80 km pour les sylphes, 4,8 km pour le Mont-Blanc. Lequel est au-dessus de la ligne d'horizon ?

#### Solution
Le Pic du Midi de Bigorre est au milieu de la chaîne des Pyrénées ; les Alpes françaises en sont à environ 500 km (5 à 6 degrés de longitude, 2 à 3 degrés de latitude) :

$$\boxed{d \approx 5\times10^{5}\ \text{m}\ \text{(de l'ordre de 500 km)}}$$

Géométrie : avec $\theta$ la séparation angulaire vue du centre C, la corde vaut $d = 2R_T\sin(\theta/2)$ et l'altitude de la tangente en A au-dessus du sol en M vaut $h = R_T(1/\cos\theta - 1)$. Comme $d \ll R_T$ (500 km $\ll$ 6400 km), $\theta \approx d/R_T$ et la flèche se réduit à :

$$h \simeq \frac{d^2}{2R_T}$$

$$h \simeq \frac{(5\times10^{5})^2}{2\times6{,}4\times10^{6}}$$

$$\boxed{h \approx 2\times10^{4}\ \text{m} = 20\ \text{km}}$$

Les sylphes (40 à 80 km) sont au-dessus de $h \approx 20$ km : la Terre ne fait pas obstacle, **on peut voir des sylphes alpins depuis le Pic du Midi sans réfraction**. Le Mont-Blanc (4,8 km) est en dessous : **il n'est pas visible** dans ce modèle (observateur au niveau du sol, sans réfraction).

> [!METHODE]
> Altitude minimale visible à la distance d depuis le sol : $h_{min} = d^2/(2R_T)$ (formule de la « courbure terrestre »), valable pour d << RT.

> [!PIEGE]
> Ne pas oublier que l'énoncé demande de négliger l'altitude du Pic du Midi : avec 2877 m d'altitude, le calcul changerait ; ici, l'observateur est ramené au niveau de la mer.

### Q3
> [!INDICATION]
> Calculer d'abord le rapport I_filtrée/I_visible pour un éclair classique à partir des deux nombres donnés (836 et 30 LSB). Ce rapport calibre ce qu'est un éclair.

> [!INDICATION]
> Quelle raie caractéristique des sylphes le filtre à 761 nm sélectionne-t-il ? Sur la figure 4, la détection repérée a-t-elle un rapport I_761/I_vis comparable à celui de l'éclair, ou très différent ?

#### Solution
Pour un éclair classique, le rapport vaut 30/836 :

$$\boxed{r_{\text{éclair}} \approx 4\times10^{-2}}$$

Les sylphes émettent fortement la raie à 762 nm du N2 (bande 1P), que le filtre étroit à 761 nm transmet ; un éclair, spectre continu, répartit son énergie sur tout le visible. Sur la figure 4, la zone détectée (trait noir sur l'image visible) correspond à un signal intense sur l'image filtrée, pour un signal visible faible : son rapport $I_{761}/I_{\text{vis}}$ est très supérieur à $4\times10^{-2}$. La comparaison des deux images prouve donc la détection d'un **sylphe**, et non d'un éclair. (Figure en image : lecture qualitative.)

### Q4
> [!INDICATION]
> Quelles hypothèses rendent la Terre « ponctuelle » pour le théorème de Gauss ? Appliquer Gauss sur une sphère de rayon RT + hiss.

#### Solution
Hypothèses : répartition de masse à symétrie sphérique autour du centre terrestre, de masse totale $M_T$ ; ISS assimilée à un point à l'extérieur. Gauss sur la sphère de rayon $r = R_T + h_{iss}$ :

$$\oint \vec{G}\cdot d\vec{S} = -4\pi G M_T$$

$$G(r) = \frac{G M_T}{r^2}$$

Avec $g_0 = GM_T/R_T^2$ :

$$\boxed{G_{iss} = g_0\left(1+\frac{h_{iss}}{R_T}\right)^{-2}}$$

> [!METHODE]
> Champ de gravitation d'une distribution sphérique : à l'extérieur, tout se passe comme si toute la masse était au centre.

### Q5
> [!INDICATION]
> Pourquoi la vitesse est-elle constante sur l'orbite circulaire ? (La force de gravitation travaille-t-elle ?) Puis projeter le PFD sur la normale.

#### Solution
Sur l'orbite circulaire, la gravitation est radiale donc perpendiculaire à la vitesse : elle ne travaille pas, l'énergie cinétique est constante, **$v_{iss}$ est constante**. Projection du PFD sur la normale :

$$\frac{v_{iss}^2}{R_T+h_{iss}} = G_{iss}$$

$$v_{iss} = \sqrt{\frac{g_0 R_T^2}{R_T+h_{iss}}}$$

L'application numérique donne $v_{iss} \approx 7{,}7\times10^{3}$ m/s, soit :

$$\boxed{v_{iss} \approx 8\ \text{km}\cdot\text{s}^{-1}\ \text{(1 chiffre significatif)}}$$

### Q6
> [!INDICATION]
> Période = circonférence / vitesse. Pour le lien avec Kepler : éliminer v entre v² = GM/a et T = 2πa/v.

#### Solution
$$T_{iss} = \frac{2\pi(R_T+h_{iss})}{v_{iss}}$$

L'application numérique donne $T_{iss} \approx 5{,}6\times10^{3}$ s ≈ 93 min, soit :

$$\boxed{T_{iss} \approx 6\times10^{3}\ \text{s}\ \text{(1 chiffre significatif)}}$$

Avec $v^2 = GM_T/a$ et $a = R_T + h_{iss}$ : $T^2 = 4\pi^2 a^3/(GM_T)$, donc $T^2/a^3$ est constant : **troisième loi de Kepler**.

### Q7
> [!INDICATION]
> Quels ordres de grandeur comparer ? Durée du sylphe (intro) × vitesse de l'ISS = déplacement pendant le sylphe, à comparer à la distance ISS–sylphe. Durée du passage au-dessus de la zone visible à comparer à la durée du sylphe.

> [!INDICATION]
> Pour la précision : combien d'images par sylphe à 25–30 images/s ? Quel angle balaye la visée pendant le sylphe (déplacement / distance) ?

#### Solution
- Durée du sylphe $\Delta t \approx 0{,}3$ s ; déplacement de l'ISS pendant ce temps : $v\Delta t \approx 2$ km, négligeable devant la distance ISS–sylphe ≈ 340 km (sylphe à 60 km, ISS à 400 km) : le sylphe reste dans le champ à visée verticale.
- Rayon d'horizon depuis 400 km : $d_h \approx \sqrt{2R_T h} \approx 2\times10^{6}$ m ; durée du passage au-dessus du disque visible : $2d_h/v \approx 6\times10^{2}$ s ≈ 10 min $\gg 0{,}3$ s : l'enregistrement continu pendant le passage capture toute l'évolution du sylphe.
- Précision temporelle : à 25–30 images/s, un sylphe de 0,3 s donne ~10 images. Précision angulaire : $2\times10^{3}/3{,}4\times10^{5} \approx 6\times10^{-3}$ rad ≈ 0,3°, petit devant la taille angulaire du sylphe (quelques degrés).

Conclusion : l'enregistrement complet est possible et bien résolu temporellement ; la limite vient des caractéristiques des caméras (champ, cadence), non lisibles sur la figure 4 (image).

> [!PIEGE]
> Ne pas confondre la vitesse de l'ISS (7,7 km/s) avec la durée du passage : c'est le rapport déplacement/distance qui compte pour le « filé », et il est faible.

### Q8
> [!INDICATION]
> Écrire la loi de la statique des fluides, y remplacer la masse volumique par la loi des gaz parfaits, et projeter sur la verticale. Quelles sont les deux dépendances en z qui apparaissent ?

#### Solution
$$\overrightarrow{\nabla}P = \rho\,\vec{g}$$

avec $\vec{g} = -\frac{g_0}{(1+z/R_T)^2}\vec{e_z}$ et $\rho = \frac{PM}{R T_0(1-z/\ell)}$ :

$$\boxed{\frac{dP}{dz} = -\frac{P}{H}\,\frac{1}{(1-z/\ell)(1+z/R_T)^2}}$$

$$\boxed{H = \frac{RT_0}{Mg_0}}$$

$$H = \frac{8{,}3\times290}{29\times10^{-3}\times9{,}8}$$

$$\boxed{H \approx 8\ \text{km}\ \text{(1 chiffre significatif)}}$$

### Q9
> [!INDICATION]
> Poser ε = ℓ/RT et décomposer F(z) = 1/[(1−z/ℓ)(1+z/RT)²] sous la forme α/(1−z/ℓ) + (β+γz)/(1+z/RT)². Identifier α, β, γ.

> [!INDICATION]
> ε vaut environ 8×10⁻³ : quelles approximations sur α, β, γ ? Intégrer ensuite dP/P = −F dz/H (penser à ln(1+z/RT) ≈ z/RT).

#### Solution
Avec $\varepsilon = \ell/R_T$, l'identification donne :

$$\alpha = \frac{1}{1+\varepsilon(2+\varepsilon)}$$

$$\beta = \alpha\varepsilon(2+\varepsilon)$$

$$\gamma = \frac{\alpha\varepsilon}{R_T}$$

Comme $\varepsilon \approx 8\times10^{-3} \ll 1$ :

$$\boxed{\alpha \approx 1}$$

$$\boxed{\beta \approx 2\varepsilon}$$

$$\boxed{\gamma \approx \varepsilon/R_T}$$

Intégration entre 0 et $z$ (avec $z \ll R_T$) :

$$\ln\frac{P}{P_0} = \frac{\alpha\ell}{H}\ln\left(1-\frac{z}{\ell}\right) - \frac{\beta}{H}\frac{z}{1+z/R_T}$$

$$\boxed{P(z) = P_0\left(1-\frac{z}{\ell}\right)^{A}\exp\left[B\frac{z}{1+z/R_T}\right]}$$

$$\boxed{A \approx \frac{\ell}{H}}$$

$$\boxed{B \approx -\frac{2\ell}{H R_T}}$$

> [!METHODE]
> Décomposition en éléments simples d'un produit de termes linéaires en z, puis intégration terme à terme de dP/P.

### Q10
> [!INDICATION]
> Comparer les échelles : H ≈ 8 km, ℓ = 50 km, RT = 6400 km. Dans la zone où P est appréciable (z ~ H), que valent z/ℓ et z/RT ?

#### Solution
Pour $z \sim H \approx 8$ km : $z/\ell \lesssim 0{,}16 \ll 1$ et $z/R_T \ll 1$, donc $(1-z/\ell)^{\ell/H} \approx e^{-z/H}$ et l'exponentielle corrective $\approx 1$ (car $2\ell/R_T \approx 0{,}016 \ll 1$) :

$$\boxed{P(z) \approx P_0 e^{-z/H}}$$

$$\boxed{H \approx 8\ \text{km}}$$

Cela revient à négliger la variation de température (isotherme à $T_0$) et celle de $g$ avec l'altitude : loi barométrique classique.

### Q11
> [!INDICATION]
> Le modèle est « censé » valable jusqu'à 50 km (où T s'annulerait). Quelle hypothèse physique devient fausse bien avant, vers 15–20 km ?

#### Solution
C'est la loi de température $T = T_0(1-z/\ell)$ qui devient fausse : dans la réalité, la tropopause est vers 12–20 km et la température **remonte** ensuite dans la stratosphère (absorption UV par l'ozone). Au-delà d'environ 20 km, le modèle sous-estime donc la température, donc la pression (écart visible sur la figure 5 entre modèle et mesures).

### Q12
> [!INDICATION]
> P_O2(z) = 0,2 P(z). Comparer la colonne de O2 traversée depuis le sol (visée d'un sylphe à 40–80 km) et depuis l'ISS (visée verticale, atmosphère au-dessus du sylphe seulement). Donner des ordres de grandeur de P à 40, 60, 80 km.

#### Solution
Depuis le sol, la visée traverse toute la basse atmosphère : colonne de O2 maximale, transmission à 762 nm quasi nulle (figure 2) → la raie à 762 nm est inobservable depuis le sol. Depuis l'ISS, seules les couches au-dessus du sylphe absorbent : à 60 km, $P = 20$ Pa donc $P_{O_2} \approx 4$ Pa ; à 40 km, $P \sim 10^{2}$–$10^{3}$ Pa. La colonne de O2 est ~$10^{4}$–$10^{5}$ fois plus faible : la raie à 762 nm atteint la caméra filtrée. D'où : observation depuis le sol en rouge (hors bandes de l'O2), mais raie à 762 nm réservée à l'observation spatiale (au-delà de ~40 km), comme celle de l'ISS.

#### Compléments de cours — Partie I (observation et atmosphère)

**Visibilité et horizon terrestre.** Depuis un observateur au niveau du sol, l'altitude minimale visible à la distance horizontale $d$ est $h_{min} \approx d^2/(2R_T)$ (pour $d \ll R_T$) : la Terre « bombe » sous la ligne de visée. Un objet d'altitude $h$ à la distance $d$ est visible si et seulement si $h > d^2/(2R_T)$. La réfraction atmosphérique abaisse artificiellement l'horizon (rayon terrestre effectif $R_T/(1-k)$, $k \approx 0{,}13$), ce que le sujet exclut ici.

**Satellite circulaire.** Théorème de Gauss + symétrie sphérique : $G(r) = GM/r^2$ à l'extérieur. Orbite circulaire de rayon $a$ : la force est perpendiculaire à la vitesse (pas de travail, vitesse constante) et $v^2/a = GM/a^2$, d'où $v = \sqrt{GM/a}$ et $T = 2\pi a/v = 2\pi\sqrt{a^3/(GM)}$ : $T^2 \propto a^3$ (Kepler III). Application ISS : $a = R_T + h \approx 6800$ km, $v \approx 7{,}7$ km/s, $T \approx 5560$ s ≈ 93 min.

**Statique de l'atmosphère.** $\overrightarrow{\nabla}P = \rho\vec{g}$ ; gaz parfait $P = \rho RT/M$. Avec $T = T_0(1-z/\ell)$ et $g(z) = g_0/(1+z/R_T)^2$ : $dP/dz = -(P/H)/[(1-z/\ell)(1+z/R_T)^2]$, $H = RT_0/(Mg_0) \approx 8{,}5$ km. Décomposition en éléments simples puis intégration : $P(z) = P_0(1-z/\ell)^{\ell/H}\exp[-2\ell z/(H R_T(1+z/R_T))]$ environ. Dans la gamme utile ($z \lesssim H \ll \ell, R_T$), on retrouve la loi barométrique isotherme $P \approx P_0 e^{-z/H}$. Le modèle à gradient linéaire cesse d'être valable vers 20 km car la température réelle remonte dans la stratosphère au-dessus de la tropopause.

**Absorption atmosphérique et observation spatiale.** La bande A de l'O2 à 762 nm absorbe fortement sur un trajet de plusieurs dizaines de km d'air ; la colonne d'absorbant au-dessus de 40–60 km est négligeable, d'où l'intérêt d'observer depuis l'espace (caméra filtrée à 761 nm de l'ISS).

## Partie II — Une atmosphère électrique

Cette partie établit la propagation d'une onde électromagnétique dans un plasma d'électrons sans collisions, puis en déduit la fréquence de coupure qui explique les échos radar. **Rappels de cours** : force de Lorentz $\vec{F} = q(\vec{E} + \vec{v}\wedge\vec{B})$ ; pour une onde plane, Maxwell-Faraday donne $B = (k/\omega)E = E/v_\phi$ ; équations de Maxwell avec $\vec{j}$ ; relation de dispersion du plasma $\omega^2 = \omega_p^2 + c^2k^2$ ; conductivité complexe $\sigma$, puissance moyenne $\frac{1}{2}\mathrm{Re}(\sigma)|E|^2$ ; coupure quand $k^2 < 0$ (onde évanescente).

### Q13
> [!INDICATION]
> Exprimer B en fonction de E pour une onde plane (Maxwell-Faraday). Quelle est la vitesse de phase minimale dans ce plasma ? Conclure sur B/E, puis sur le rapport des deux termes de la force de Lorentz.

#### Solution
Maxwell-Faraday : $\vec{k}\wedge\vec{E} = \omega\vec{B}$, donc $B/E = k/\omega = 1/v_\phi \le 1/c$ (car $v_\phi \ge c$ dans ce plasma, voir Q15). Alors :

$$\frac{|{-e}\vec{v}\wedge\vec{B}|}{|{-e}\vec{E}|} \le \frac{v}{c}$$

et ce rapport est $\ll 1$ puisque les électrons sont non relativistes. La composante magnétique de la force de Lorentz est négligeable.

### Q14
> [!INDICATION]
> Pourquoi les ions contribuent-ils négligeablement au courant (comparer les masses) ? Écrire le PFD de l'électron, le passer en complexe, en déduire j puis σ = j/E.

> [!INDICATION]
> σ est-elle réelle ou imaginaire ? Que vaut alors la puissance moyenne transférée ⟨j·E⟩ ?

#### Solution
$v_i/v_e = m_e/m_i \sim 2\times10^{-5}$ : les ions sont trop lents pour contribuer au courant. PFD de l'électron : $i\omega m_e\vec{v} = -e\vec{E}$, donc $\vec{v} = (ie/m_e\omega)\vec{E}$ et $\vec{j} = -ne\vec{v}$ :

$$\boxed{\sigma_p = \frac{\vec{j}}{\vec{E}} = -\frac{i n e^2}{m_e\omega}}$$

$\sigma_p$ est purement imaginaire : $\langle\vec{j}\cdot\vec{E}\rangle = \frac{1}{2}\mathrm{Re}(\sigma_p)|E_0|^2 = 0$. Sans collisions, **aucune puissance moyenne n'est transférée** à l'électron (pas d'effet Joule) : l'énergie oscille entre le champ et les électrons.

> [!PIEGE]
> Un plasma sans collisions ne chauffe pas : l'absence de partie réelle de σ est exactement l'absence de dissipation.

### Q15
> [!INDICATION]
> Partir de Maxwell-Ampère, prendre le rotationnel de Maxwell-Faraday, utiliser l'identité du formulaire. Pour l'onde plane transverse, rot rot E = k²E. Introduire j = σE.

#### Solution
$$\overrightarrow{\mathrm{rot}}\,\overrightarrow{\mathrm{rot}}\,\vec{E} = -\mu_0\frac{\partial\vec{j}}{\partial t} - \mu_0\varepsilon_0\frac{\partial^2\vec{E}}{\partial t^2}$$

Avec $\vec{j} = \sigma_p\vec{E}$, $\sigma_p = -ine^2/(m_e\omega)$, et $\overrightarrow{\mathrm{rot}}\,\overrightarrow{\mathrm{rot}}\,\vec{E} = k^2\vec{E}$ (onde transverse) :

$$\boxed{k^2 = \frac{\omega^2-\omega_p^2}{c^2}}$$

$$\boxed{\omega_p^2 = \frac{ne^2}{\varepsilon_0 m_e}}$$

Relation de dispersion : $\omega^2 = \omega_p^2 + c^2k^2$.

### Q16
> [!INDICATION]
> La propagation exige k réel : quelle condition sur ω ? Que se passe-t-il si ω < ω_p (k imaginaire) ? Formule de f_p, puis application numérique avec n = 10¹¹ m⁻³.

#### Solution
k réel équivaut à $\omega \ge \omega_p$, soit $f \ge f_p$ avec :

$$f_p = \frac{1}{2\pi}\sqrt{\frac{ne^2}{\varepsilon_0 m_e}}$$

Si $f < f_p$ : $k = i\kappa$, onde évanescente en $e^{-\kappa z}$, pas de propagation (réflexion totale). Application pour $n = 10^{11}$ m⁻³ :

$$\omega_p^2 = \frac{10^{11}\times(1{,}6\times10^{-19})^2}{8{,}9\times10^{-12}\times9{,}1\times10^{-31}}$$

avec $\omega_p \approx 1{,}8\times10^{7}$ rad/s, d'où :

$$\boxed{f_p \approx 3\times10^{6}\ \text{Hz} = 3\ \text{MHz}}$$

### Q17
> [!INDICATION]
> Calculer la densité critique n_c réfléchie par le radar à 2,2 MHz (f_p(n_c) = 2,2 MHz). Comparer à 10¹¹ m⁻³. Que révèlent alors les échos de la figure 6 ?

#### Solution
$n_c$ telle que $f_p(n_c) = 2{,}2$ MHz :

$$n_c = \frac{\varepsilon_0 m_e(2\pi f)^2}{e^2}$$

$$\boxed{n_c \approx 6\times10^{10}\ \text{m}^{-3}}$$

Comme les sylphes ionisent le milieu à $n \sim 10^{11}$ m⁻³ > $n_c$, l'onde à 2,2 MHz est réfléchie par le volume ionisé de la décharge : les échos de la figure 6 (image) se concentrent au-dessus de l'orage de 13 h 39 et matérialisent l'ionisation produite par le sylphe. Le radar HF détecte et localise ainsi le phénomène depuis le sol ; le nombre et l'étendue des échos renseignent sur le volume ionisé.

> [!METHODE]
> Un radar sonde une fréquence f est réfléchi par tout plasma où n dépasse ε0 m_e (2πf)²/e² : c'est une mesure de densité électronique par réflexion (sonde ionosphérique).

#### Compléments de cours — Partie II (onde dans un plasma)

**Force de Lorentz dans une onde.** Pour une onde plane, $B = E/v_\phi$ avec $v_\phi \ge c$ dans un plasma (dispersion ci-dessous), donc $vB/E \le v/c \ll 1$ pour des électrons non relativistes : on oublie la partie magnétique.

**Conductivité d'un plasma sans collisions.** PFD : $m_e\,d\vec{v}/dt = -e\vec{E}$, soit $\vec{v} = (ie/m_e\omega)\vec{E}$ en complexe ; $\vec{j} = -ne\vec{v}$ donne $\sigma_p = -ine^2/(m_e\omega)$, imaginaire pur. Puissance moyenne $\frac{1}{2}\mathrm{Re}(\sigma)|E|^2 = 0$ : pas de dissipation sans chocs (le champ accélère puis ralentit l'électron sur une période).

**Relation de dispersion.** Maxwell-Ampère + Maxwell-Faraday + $\vec{j} = \sigma\vec{E}$ : $k^2 = \mu_0\varepsilon_0\omega^2 - \mu_0 ne^2/m_e$, soit $\omega^2 = \omega_p^2 + c^2k^2$ avec la **pulsation plasma** $\omega_p = \sqrt{ne^2/(\varepsilon_0 m_e)}$. Conséquences : $v_\phi = \omega/k \ge c$ ; si $\omega < \omega_p$, k est imaginaire, l'onde est évanescente et réfléchie ; la fréquence de coupure $f_p = \omega_p/2\pi$ vaut ≈ 3 MHz pour $n = 10^{11}$ m⁻³ (densité caractéristique des sylphes), ce qui explique qu'un radar à 2,2 MHz soit réfléchi par les régions ionisées des sylphes (n_c ≈ 6×10¹⁰ m⁻³ à 2,2 MHz).

## Partie III — Formation avalancheuse de courant

Dernière partie : modèle statistique des chocs (Q18–Q20), bilan énergétique de l'ionisation par le champ local (Q21), rôle des électrons cosmiques relativistes (Q22–Q23), et croissance de la cascade jusqu'à la densité des sylphes (Q24). **Rappels de cours** : probabilité de choc sur une tranche dx = section efficace totale / section, d'où une loi exponentielle ; espérance d'une loi exponentielle = 1/λ ; énergie gagnée par un électron accéléré sur une distance d : eEd ; énergie de masse $m_ec^2 \approx 0{,}5$ MeV, facteur $\gamma = 1 + E_c/(m_ec^2)$, $v = c\sqrt{1-1/\gamma^2}$ ; croissance exponentielle d'une avalanche.

### Q18
> [!INDICATION]
> Entre x et x+dx, quelle section efficace totale présentent les molécules de la tranche (section Σ, épaisseur dx, densité n_mo) ? En déduire la probabilité de choc d'un électron sur cette tranche, puis dN.

#### Solution
Section efficace totale des molécules de la tranche : $n_{mo}S_{eff}\,\Sigma\,dx$ ; probabilité de choc : $n_{mo}S_{eff}\,dx$. Donc :

$$dN = -N(x)\,n_{mo}S_{eff}\,dx$$

$$\boxed{N(x) = N_0 e^{-n_{mo}S_{eff}x}}$$

> [!METHODE]
> « Probabilité de survie sans choc » = loi exponentielle, d'où le libre parcours moyen = 1/(n S_eff).

### Q19
> [!INDICATION]
> La densité de probabilité du premier choc en x est −dN/N0/dx. Calculer l'espérance ⟨x⟩ = ∫ x p(x) dx.

#### Solution
$p(x) = n_{mo}S_{eff}e^{-n_{mo}S_{eff}x}$ (loi exponentielle de paramètre $n_{mo}S_{eff}$) :

$$\ell_{pm} = \langle x\rangle = \int_0^\infty x\,n_{mo}S_{eff}e^{-n_{mo}S_{eff}x}dx$$

$$\boxed{\ell_{pm} = \frac{1}{n_{mo}S_{eff}}}$$

### Q20
> [!INDICATION]
> Ordre de grandeur de S_eff : comparer à la section géométrique d'une molécule de N2 (quelques dixièmes de nm). Puis n_mo = P3/(k_B T3) à 60 km, et ℓ_pm = 1/(n_mo S_eff).

#### Solution
Taille de N2 : quelques 10⁻¹ nm, section géométrique $\pi a^2 \sim 10^{-19}$ m² ; l'électron, ponctuel, interagit à courte distance : $S_{eff} \sim 10^{-20}$ m² (rayon efficace ≈ 6×10⁻¹¹ m). À 60 km, gaz parfait :

$$n_{mo} = \frac{P_3}{k_B T_3}$$

$$n_{mo} = \frac{20}{1{,}4\times10^{-23}\times260}$$

avec $n_{mo} \approx 5\times10^{21}$ m⁻³, puis :

$$\ell_{pm} = \frac{1}{5\times10^{21}\times10^{-20}}$$

$$\boxed{\ell_{pm} \approx 2\times10^{-2}\ \text{m} = 2\ \text{cm}}$$

### Q21
> [!INDICATION]
> Énergie maximale gagnée par un électron accéléré par E sur un libre parcours moyen : eEℓ_pm, en eV. Comparer à E_i = 16 eV. Alternative : sur quelle distance faut-il accélérer sans collision pour atteindre 16 eV ?

#### Solution
$$W = eE\ell_{pm}$$

$$W \approx 2\ \text{eV}$$

Distance nécessaire sans collision : $E_i/(eE) = 16/100 = 0{,}16$ m = 16 cm $\gg \ell_{pm} \approx 2$ cm. Entre deux chocs l'électron gagne ≈ 2 eV $\ll 16$ eV : **un électron initialement au repos ne peut pas ioniser N2** dans le champ local de 100 V/m.

> [!PIEGE]
> Convertir 16 eV en volts équivalents (16 V) et diviser par le champ (100 V/m) : on trouve la distance d'accélération nécessaire, à comparer au libre parcours moyen — c'est le critère « runaway ».

### Q22
> [!INDICATION]
> Calculer l'énergie de masse m_e c² en eV (1 eV = 1,6×10⁻¹⁹ J). La comparer à 1 MeV. Que vaut γ, puis v/c ?

#### Solution
$$m_e c^2 = 9{,}1\times10^{-31}\times(3{,}0\times10^{8})^2$$

soit $m_e c^2 \approx 0{,}5\ \text{MeV}$. $E_c = 1$ MeV $> m_ec^2$ : $\gamma = 1 + 1/0{,}5 \approx 3$ et $v = c\sqrt{1-1/\gamma^2} \approx 0{,}94\,c$. **L'électron de 1 MeV est nécessairement relativiste.**

### Q23
> [!INDICATION]
> Décrire la chaîne : électron primaire énergétique → ionisation → électrons secondaires accélérés → nouvelles ionisations → multiplication. Quel type de croissance ?

#### Solution
L'électron primaire cosmique (relativiste, énergie très supérieure à $E_i$) ionise les molécules de N2 sur son trajet ; chaque choc libère un électron secondaire, accéléré par le champ, qui ionise à son tour, etc. Le nombre d'électrons double à chaque génération : croissance exponentielle $2^N$, c'est la **cascade avalancheuse**. Il se forme un canal conducteur ionisé entre le sommet des nuages et l'ionosphère — le courant à l'origine du sylphe.

### Q24
> [!INDICATION]
> Modéliser : après N étapes, combien d'électrons (2^N) ? Dans quel volume (taille N ℓ_pm, donc volume (Nℓ_pm)³) ? Écrire n = 2^N/(Nℓ_pm)³ = 10¹¹ m⁻³ avec ℓ_pm = 1 cm, et ramener à une équation du type 2^N = 10⁵ N³.

> [!INDICATION]
> Résoudre graphiquement (figure 7 : tracer les deux membres, lire l'intersection) ou par essais successifs.

#### Solution
$$n = \frac{2^N}{(N\ell_{pm})^3}$$

Avec $\ell_{pm} = 10^{-2}$ m et $n = 10^{11}$ m⁻³ :

$$2^N = 10^{5}N^3$$

En traçant $N \mapsto 2^N$ et $N \mapsto 10^{5}N^3$ (les deux courbes de la figure 7), l'intersection est entre 31 et 32 ($2^{31} \approx 2\times10^{9}$ ; $10^{5}\times31^3 \approx 3\times10^{9}$) :

$$\boxed{N \approx 30\ \text{(1 chiffre significatif)}}$$

soit une trentaine d'étapes, sur une longueur d'avalanche $N\ell_{pm} \approx 0{,}3$ m. (Figure 7 en image : intersection lue sur les courbes.)

> [!PIEGE]
> Ne pas écrire n = 2^N/(Nℓ_pm) au lieu de (Nℓ_pm)³ : le volume a pour taille caractéristique Nℓ_pm dans les trois directions.

#### Compléments de cours — Partie III (chocs et avalanche)

**Statistique des collisions.** Sur une tranche d'épaisseur dx, la probabilité de choc vaut $n_{mo}S_{eff}\,dx$ (section efficace totale sur section totale). Le nombre de particules n'ayant pas encore chocé suit $N(x) = N_0 e^{-n_{mo}S_{eff}x}$ (loi exponentielle), et le libre parcours moyen vaut $\ell_{pm} = \langle x\rangle = 1/(n_{mo}S_{eff})$. Ordres de grandeur : $S_{eff} \sim 10^{-20}$ m² pour un électron sur N2 ; à 60 km ($P = 20$ Pa, $T = 260$ K), $n_{mo} = P/(k_BT) \approx 5\times10^{21}$ m⁻³, d'où $\ell_{pm} \approx 2$ cm.

**Ionisation par le champ local.** Un électron accéléré par E gagne $eE\ell$ par libre parcours ; ici ≈ 2 eV $\ll E_i = 16$ eV (N2) : pas d'ionisation « thermique ». Il faut des électrons « runaway », déjà très énergétiques (cosmiques, ~1 MeV), pour déclencher la cascade. Un électron de 1 MeV est relativiste car $m_ec^2 \approx 0{,}5$ MeV ($\gamma \approx 3$, $v \approx 0{,}94c$).

**Avalanche.** Si chaque électron produit un nouvel électron par étape, $N_e = 2^N$ après N étapes. Dans un volume de taille $N\ell_{pm}$, la densité atteinte est $n = 2^N/(N\ell_{pm})^3$ ; avec $\ell_{pm} = 1$ cm, $n = 10^{11}$ m⁻³ est atteinte pour $2^N = 10^{5}N^3$, soit $N \approx 31 \approx 30$ (1 chiffre significatif), sur une longueur d'environ 30 cm.

## Bilan

**Méthodes à retenir** :

- Visibilité depuis le sol : altitude minimale visible à la distance $d$, $h \approx d^2/(2R_T)$ (Q2) — comparer aux altitudes du phénomène (40–80 km pour les sylphes, 4,8 km pour le Mont-Blanc) ;
- Orbite circulaire : Gauss + symétrie sphérique ($G = GM/r^2$), vitesse constante (la gravitation ne travaille pas), $v = \sqrt{g_0R_T^2/(R_T+h)} \approx 8$ km/s, $T \approx 6\times10^{3}$ s, et Kepler III $T^2/a^3 = 4\pi^2/(GM_T)$ (Q4–Q6) ;
- Atmosphère : statique des fluides + gaz parfait + $T(z)$ et $g(z)$ donnés → $dP/dz = -(P/H)F(z)$, décomposition en éléments simples, intégration ; limite : $P \approx P_0e^{-z/H}$, $H = RT_0/(Mg_0) \approx 8$ km (Q8–Q10) ; le gradient de température linéaire cesse d'être valable vers 20 km (tropopause) (Q11) ; la raie O2 à 762 nm n'est observable que depuis l'espace (Q1, Q3, Q12) ;
- Onde dans un plasma sans collisions : $F_m/F_e \le v/c \ll 1$, $\sigma_p = -ine^2/(m_e\omega)$ imaginaire pur (pas de puissance moyenne transférée), $k^2 = (\omega^2-\omega_p^2)/c^2$, coupure $f_p = \omega_p/2\pi \approx 3$ MHz pour $n = 10^{11}$ m⁻³ ; un radar à 2,2 MHz est réfléchi pour $n \ge 6\times10^{10}$ m⁻³ → détection des sylphes (Q13–Q17) ;
- Chocs et avalanche : $N(x) = N_0e^{-nS_{eff}x}$, $\ell_{pm} = 1/(n_{mo}S_{eff}) \approx 2$ cm à 60 km, pas d'ionisation thermique (2 eV $\ll$ 16 eV), électron de 1 MeV relativiste, cascade $2^N$ dans $(N\ell_{pm})^3$ → $n = 10^{11}$ m⁻³ pour $N \approx 30$ (Q18–Q24).

**Pré-requis à revoir** : théorème de Gauss et gravitation, lois de Kepler, statique des fluides et gaz parfait, équations de Maxwell dans un milieu conducteur, loi exponentielle et espérance, cinématique relativiste (énergie de masse, facteur γ).

**Questions classiques transposables à d'autres sujets** : Q2 (horizon terrestre), Q5–Q6 (satellite, Kepler), Q8–Q10 (barométrie avec gradients), Q15–Q16 (dispersion plasma, coupure, sonde ionosphérique), Q18–Q19 (libre parcours moyen), Q21 (critère d'ionisation/runaway), Q24 (croissance exponentielle et résolution graphique).

**Limites** : figures 1 à 7 en images non OCRisées — pour Q1, Q3, Q7, Q17, Q24, la méthode et la réponse déductible du texte sont données, les lectures graphiques sont signalées (voir la revue).
