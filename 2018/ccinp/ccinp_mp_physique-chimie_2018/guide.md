# CCINP MP — Physique-chimie 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/ba78c0d7e98c594c87cc0099cf532260a3394dbc#diff-e748c22bca28391e23e23d89d8f43bec9489d927711aea6f0de42704e62e1f0e) |

## Présentation du sujet

Épreuve spécifique de Physique-Chimie du concours CCINP, filière MP, session 2018 (mercredi 2 mai, 8 h – 12 h, **calculatrices autorisées**). Le sujet, intitulé « Objectif Lune », comporte **trois parties totalement indépendantes** et **47 questions** :

- **Partie I — On vise la Lune (Q1–Q25)** : théorème de Gauss et analogie électrostatique/gravitation (Q1–Q3) ; référentiels, mouvement de la Lune, marées et ralentissement de la rotation terrestre (Q4–Q13) ; télémétrie laser, atmosphère isotherme et propagation dans l'ionosphère (Q14–Q25) ;
- **Partie II — On part vers la Lune (Q26–Q31)** : écoulement isentropique dans une tuyère, premier principe en système ouvert, vitesse d'éjection d'un gaz parfait ;
- **Partie III — On vit sur la Lune (Q32–Q47)** : chimie du silicium et du sol lunaire (Q32–Q40), électrolyse de l'eau (Q41–Q42), bases de données SQL et Python (Q43–Q45), vitesse de libération et déplacements (Q46–Q47).

**Notions du programme mobilisées** : électrostatique et gravitation (Gauss, analogie), mécanique du point et référentiels non galiléens, troisième loi de Kepler, théorème du moment cinétique, optique géométrique et électromagnétisme dans un plasma (équations de Maxwell), thermodynamique des gaz parfaits et des réactions chimiques ($\Delta_r H^{\circ}$, $\Delta_r S^{\circ}$, $\Delta_r G^{\circ}$, $K^{0}$), cristallographie (maille cfc/diamant), électrochimie (électrolyse, surtensions), bases de données (SQL) et Python (`matplotlib`).

**Difficulté et gestion du temps** : 4 h pour 47 questions, soit environ 5 minutes par question. Les questions de cours ou d'application numérique directe (Q1–Q3, Q5, Q15–Q18, Q24–Q25, Q27–Q28, Q33–Q34, Q41, Q43–Q46) rapportent vite des points et ne doivent pas être manquées. Les questions plus délicates (Q12–Q13 sur les marées, Q21–Q23 sur le plasma, Q38–Q39 sur la réduction de la silice) demandent de poser calmement les équations. Les questions Q43–Q45 (SQL/Python) sont rapides si l'on connaît les syntaxes de base.

**Remarque sur l'énoncé** : les figures du sujet ne sont pas reproduites. En Q25, l'énoncé imprime $\lambda = 0{,}532$ nm pour le laser ; la valeur réelle est 532 nm, sans effet sur les conclusions.

## Partie I — On vise la Lune

Cette partie passe de l'électrostatique « de cours » (Q1–Q3) à la mécanique céleste simplifiée (Q4–Q13), puis à l'optique et à l'électromagnétisme appliqués à la télémétrie laser (Q14–Q25). **Rappels de cours** : théorème de Gauss $\oiint \vec{E}\cdot\mathrm{d}\vec{S} = Q_{\text{int}}/\varepsilon_0$ et son analogue gravitationnel $\oiint \vec{G}\cdot\mathrm{d}\vec{S} = -4\pi\mathcal{G}M_{\text{int}}$ ; un référentiel en translation par rapport à un référentiel galiléen est galiléen si l'accélération de son origine est négligeable ; PFD dans un référentiel non galiléen : ajouter la force d'inertie d'entraînement $-m\vec{a}_e$ ; troisième loi de Kepler pour un cercle : $V = \sqrt{\mathcal{G}M/d}$ ; théorème du moment cinétique sur un solide en rotation autour d'un axe fixe : $J\,\mathrm{d}\Omega/\mathrm{d}t = \mathcal{M}_{\text{axe}}$ ; loi de la statique des fluides $\mathrm{d}P/\mathrm{d}z = -\rho g$ ; équations de Maxwell dans un milieu matériel.

**I.1 — Symétrie sphérique et champ gravitationnel**

### Q1
> [!INDICATION]
> Quelles sont les symétries et invariances de la distribution ? Quelle direction et quelles variables pour le champ ?

> [!INDICATION]
> Appliquer le théorème de Gauss à une sphère de rayon r centrée en C, d'abord à l'extérieur (r ≥ R), puis à l'intérieur (charge intérieure proportionnelle à r³).

#### Solution
Par symétrie sphérique, $\vec{E}(M) = E(r)\vec{e_r}$ avec $r = CM$ (tout plan passant par C et M est plan de symétrie ; toute rotation autour de C laisse la distribution invariante). Gauss sur la sphère de rayon $r$ :

$$4\pi r^{2}E(r) = \frac{Q_{\text{int}}}{\varepsilon_0}$$

À l'extérieur ($r \geq R$), $Q_{\text{int}} = Q$ :

$$\boxed{\vec{E}(M) = \frac{Q}{4\pi\varepsilon_0 r^{2}}\,\vec{e_r}}$$

À l'intérieur ($r \leq R$), $Q_{\text{int}} = \rho\frac{4}{3}\pi r^{3} = Q\frac{r^{3}}{R^{3}}$ :

$$\boxed{\vec{E}(M) = \frac{Q\,r}{4\pi\varepsilon_0 R^{3}}\,\vec{e_r}}$$

Champ continu en $r = R$, nul en C.

> [!METHODE]
> Dès qu'une distribution a une symétrie sphérique (ou cylindrique), écrire le champ avec la seule composante radiale (ou orthoradiale) et appliquer Gauss sur la surface « de même symétrie ».

### Q2
> [!INDICATION]
> Écrire la loi de Newton pour la gravitation et la loi de Coulomb avec le vecteur unitaire allant de la source vers le point cible.

> [!INDICATION]
> Repérer l'analogie formelle entre les deux lois : quelle grandeur joue le rôle de la charge, et quel signe distingue la gravitation de l'électrostatique ?

#### Solution
Avec $r = PP'$ et $\vec{e_r} = \overrightarrow{PP'}/r$ :

$$\vec{F}_{\text{grav}} = -\frac{\mathcal{G} m m'}{r^{2}}\,\vec{e_r}$$

$$\vec{F}_{\text{élec}} = \frac{q q'}{4\pi\varepsilon_0 r^{2}}\,\vec{e_r}$$

Analogie : $\mathcal{G} \leftrightarrow -\frac{1}{4\pi\varepsilon_0}$, masse $\leftrightarrow$ charge ; la gravitation est toujours attractive (d'où le signe $-$).

### Q3
> [!INDICATION]
> Écrire le flux de G à travers une surface fermée quelconque par analogie avec Gauss-élec ; en déduire l'équivalent extérieur d'une sphère de masse.

> [!INDICATION]
> En C, quel argument de symétrie donne le champ ? À l'extérieur, quel champ donne une masse ponctuelle placée en C ?

#### Solution
a) Théorème de Gauss pour la gravitation :

$$\oiint_{S}\vec{G}\cdot\mathrm{d}\vec{S} = -4\pi\mathcal{G}M_{\text{int}}$$

À l'extérieur, une distribution à symétrie sphérique de masse $m$ est équivalente à une **masse ponctuelle $m$ placée au centre C**.

b) Par symétrie, $\vec{G}(C) = \vec{0}$. Pour M extérieur :

$$\boxed{\vec{G}(M) = -\frac{\mathcal{G}m}{r^{2}}\,\vec{e_r} = -\frac{\mathcal{G}m}{r^{3}}\,\overrightarrow{CM}}$$

c) Numériquement :

$$g_L = \frac{\mathcal{G}m_L}{R_L^{2}} \approx 1{,}60\ \text{m}\cdot\text{s}^{-2} \qquad g_T = \frac{\mathcal{G}m_T}{R_T^{2}} \approx 9{,}83\ \text{m}\cdot\text{s}^{-2}$$

$$\boxed{\frac{g_L}{g_T} \approx \frac{1}{6{,}1}}$$

> [!PIEGE]
> Ne pas oublier le signe $-$ dans le théorème de Gauss gravitationnel et dans le champ : la gravitation est attractive, le champ pointe vers la masse.

**I.2 — Effets de ralentissement et de modification de la distance Terre-Lune**

### Q4
> [!INDICATION]
> Pour chaque référentiel, donner l'origine et le comportement des axes (fixes ou liés à un astre).

> [!INDICATION]
> Lequel de ces référentiels l'énoncé déclare-t-il galiléen ?

#### Solution
- $R_O$ (Copernic) : origine O, barycentre du système solaire, axes vers des étoiles fixes → galiléen ;
- $R_T$ (géocentrique) : origine T, axes parallèles à ceux de $R_O$ (translation) ;
- $R_T^{*}$ (terrestre) : origine T, axes liés à la Terre (rotation $\Omega_T\vec{e_z}$) ;
- $R_L$ (sélénocentrique) : origine L, axes parallèles à ceux de $R_O$.

### Q5
> [!INDICATION]
> Un tour complet par rapport aux étoiles fixes en un jour sidéral : Ω = 2π/T.

> [!INDICATION]
> Quelle est la valeur d'un jour sidéral en secondes (un peu moins de 24 h) ?

#### Solution
$$\Omega_T \approx \frac{2\pi}{86\,164\ \text{s}} \approx 7{,}29\times10^{-5}\ \text{rad}\cdot\text{s}^{-1}$$

### Q6
> [!INDICATION]
> Un référentiel en translation est galiléen si l'accélération de son origine est négligeable : quelles échelles de temps et de distance rendent négligeables le mouvement de T autour du Soleil, puis la rotation de la Terre ?

> [!INDICATION]
> Traduire chaque condition par une inégalité entre la durée de l'étude, la période de révolution terrestre (1 an), la durée d'un jour, et les distances caractéristiques (D, rayon de la Terre).

#### Solution
$R_T$ galiléen si la durée de l'étude $\ll 1$ an et les distances $\ll D$ (attraction solaire quasi uniforme, Terre en chute libre). $R_T^{*}$ galiléen si de plus durée $\ll 1$ jour et vitesses faibles (Coriolis et entraînement centrifuge négligeables).

### Q7
> [!INDICATION]
> « Toujours la même face » = rotation propre synchrone de la révolution. Que peut-on dire de la vitesse angulaire orbitale de la Lune ?

> [!INDICATION]
> La vitesse angulaire orbitale est égale à Ω_L, donnée par l'énoncé : T = 2π/Ω_L, à convertir en jours (1 jour = 86 400 s).

#### Solution
La Lune tourne sur elle-même à la même vitesse angulaire que sa révolution autour de la Terre (rotation synchrone). La période de révolution vaut :

$$T_{\text{rev}} = \frac{2\pi}{\Omega_L} = \frac{2\pi}{2{,}66\times10^{-6}} \approx 2{,}36\times10^{6}\ \text{s} \approx \boxed{27\ \text{jours}}$$

Ordre de grandeur : quelques dizaines de jours.

### Q8
> [!INDICATION]
> Identifier le théorème (PFD dans un référentiel non galiléen) et le rôle de chaque terme : forces réelles et force d'inertie d'entraînement.

> [!INDICATION]
> Le terme −µ d²OT/dt² est-il une force réelle ou une force d'inertie ? Que devient-il si R_T est galiléen ?

#### Solution
C'est le PFD dans $R_T$ non galiléen : $\mu\,\mathrm{d}^{2}\overrightarrow{TM}/\mathrm{d}t^{2}$ = résultante $\vec{R}_{\text{ext}}$ des forces non gravitationnelles + forces de gravitation (Terre, Lune, autres astres) + force d'inertie d'entraînement (sans terme de Coriolis, $R_T$ étant en translation par rapport à $R_O$) $-\mu\,\mathrm{d}^{2}\overrightarrow{OT}/\mathrm{d}t^{2}\big|_{R_O}$. $R_T$ n'est **pas supposé galiléen** dans cette écriture (le terme d'entraînement est présent) ; il le devient dans la suite (terme supprimé).

### Q9
> [!INDICATION]
> TRC sur la Terre dans R_O galiléen : dérivée de la quantité de mouvement = résultante des forces extérieures. Quels astres attirent la Terre à ce stade de l'énoncé ?

> [!INDICATION]
> La Terre étant à symétrie sphérique, un astre exerce sur elle la force que subirait la masse m_T placée en T : m_T G(T).

#### Solution
$$\boxed{m_T\left(\frac{\mathrm{d}^{2}\overrightarrow{OT}}{\mathrm{d}t^{2}}\right)_{R_O} = m_T\,\vec{G}_{\text{Lune}}(T) + m_T\,\vec{G}_{\text{autres}}(T)}$$

Le Soleil n'est pas encore négligé à ce stade. Reporté dans Q8, ce résultat ne laisse que les termes différentiels (de marée) $\mu[\vec{G}(M) - \vec{G}(T)]$. Pour le système Terre-Lune isolé de la suite, le second membre se réduit à $\frac{\mathcal{G}m_T m_L}{d^{2}}\,\vec{u}$ avec $\vec{u} = \overrightarrow{TL}/d$.

### Q10
> [!INDICATION]
> Mouvement circulaire uniforme : écrire le PFD radial (accélération centripète V²/d) pour obtenir V ; le moment cinétique est σ = m d V (vecteurs perpendiculaires).

> [!INDICATION]
> Vérifier la compatibilité avec Q7 en formant la période 2πd/V.

#### Solution
PFD radial : $\frac{\mathcal{G}m_T}{d^{2}} = \frac{V^{2}}{d}$, donc

$$V = \sqrt{\frac{\mathcal{G}m_T}{d}} \approx \boxed{1{,}02\times10^{3}\ \text{m}\cdot\text{s}^{-1}}$$

Vitesse angulaire orbitale $V/d \approx 2{,}65\times10^{-6}$ rad/s, égale à $\Omega_L$ à moins de 1 % près (période $2\pi d/V \approx 27{,}4$ jours pour 27,3 en Q7) : **compatible avec Q7**.

Moment cinétique orbital de L en T :

$$\sigma_L(T) = m_L d V = \boxed{m_L\sqrt{\mathcal{G}m_T d} \approx 2{,}87\times10^{34}\ \text{kg}\cdot\text{m}^{2}\cdot\text{s}^{-1}}$$

### Q11
> [!INDICATION]
> Faire l'analyse dimensionnelle de la formule imprimée du couple : isoler [a] à partir de [Γ] = M L² T⁻².

> [!INDICATION]
> Dimensions usuelles : [G] = L³M⁻¹T⁻² et [Γ] = M L²T⁻² (N·m) ; poser le calcul des dimensions de δm G m_L R_T²/d³.

#### Solution
Avec $\vec{\Gamma}(T) = -a\sin(2\theta)\,\delta m\,\frac{\mathcal{G}m_L}{d^{3}}R_T^{2}\,\vec{e_z}$ et $\sin(2\theta)$ sans dimension :

$$[a] = \frac{M L^{2}T^{-2}}{M\times L^{3}M^{-1}T^{-2}\times M\times L^{-3}\times L^{2}} = \boxed{1\quad (a\ \text{est sans dimension})}$$

La constante $K$ s'exprime donc en N·m.

### Q12
> [!INDICATION]
> Appliquer le théorème du moment cinétique à la Terre en rotation autour de (T, ez), projeté sur ez : J dΩ/dt = Γ_z. Que vaut sin(2θ) à θ = 45° ?

> [!INDICATION]
> Exprimer dΩ/dt en fonction de K et J, évaluer numériquement, puis commenter sur la durée d'un an.

#### Solution
Théorème du moment cinétique appliqué à la Terre, solide en rotation autour de l'axe fixe $(T,\vec{e_z})$, dans le référentiel géocentrique supposé galiléen :

$$J\frac{\mathrm{d}\Omega_T}{\mathrm{d}t} = -K\sin(2\theta)$$

À $\theta = 45^{\circ}$, $\sin(2\theta) = 1$ ; avec $J = \frac{2}{5}m_TR_T^{2} \approx 9{,}7\times10^{37}$ kg·m² et $K = 4{,}3\times10^{16}$ SI :

$$\boxed{\frac{\mathrm{d}\Omega_T}{\mathrm{d}t} = -\frac{K}{J} \approx -4{,}4\times10^{-22}\ \text{rad}\cdot\text{s}^{-2}}$$

$$\boxed{\frac{1}{\Omega_T}\frac{\mathrm{d}\Omega_T}{\mathrm{d}t} = -\frac{K}{J\,\Omega_T} \approx -6{,}1\times10^{-18}\ \text{s}^{-1}}$$

Sur un an : $\delta\Omega_T \approx -1{,}4\times10^{-14}$ rad/s, variation relative $\approx -1{,}9\times10^{-10}$ par an (le jour s'allonge d'environ $16\ \mu$s/an). C'est une décroissance très lente mais cumulative.

> [!METHODE]
> Pour un solide en rotation autour d'un axe fixe, le théorème du moment cinétique projeté sur l'axe donne directement J dΩ/dt = moment résultant sur l'axe — c'est la méthode standard pour les couples de freinage (marées, frottements).

### Q13
> [!INDICATION]
> Dériver JΩ_T + σ_L = constante. Comment varie σ_L = m_L√(G m_T d) avec d ?

> [!INDICATION]
> Exprimer δd/d en fonction de δΩ_T sur un an (avec δΩ_T de Q12), puis évaluer δd en mètres.

#### Solution
$\sigma_L \propto \sqrt{d}$, donc $\delta\sigma_L = \frac{\sigma_L}{2}\frac{\delta d}{d}$ et :

$$J\,\delta\Omega_T + \frac{\sigma_L}{2}\frac{\delta d}{d} = 0 \ \Rightarrow\ \frac{\delta d}{d} = -\frac{2J\,\delta\Omega_T}{\sigma_L}$$

Sur un an, $\delta\Omega_T \approx -1{,}4\times10^{-14}$ rad/s :

$$\frac{\delta d}{d} \approx 9{,}4\times10^{-11} \ \Rightarrow\ \boxed{\delta d \approx 3{,}6\ \text{cm}\ \text{par an}}$$

> [!PIEGE]
> Le moment cinétique orbital varie comme √d (et non comme d) : c'est la dérivée logarithmique qui fait intervenir le facteur 1/2.

**I.3 — Distance Terre-Lune (télémétrie laser)**

### Q14
> [!INDICATION]
> Que fait une réflexion sur un miroir plan sur la composante du vecteur d'onde normale au miroir ? Et sur les deux autres composantes ? Combien de miroirs orthogonaux dans un coin de miroirs ?

> [!INDICATION]
> Au total, combien de composantes de k sont inversées après les trois réflexions ? Que vaut alors k_sortie par rapport à k_entrée ?

#### Solution
Une réflexion sur un miroir de normale $\vec{n}$ change le signe de la composante de $\vec{k}$ selon $\vec{n}$ et conserve les deux autres. Après les trois réflexions sur trois normales orthogonales, les trois composantes ont changé de signe :

$$\vec{k}_{\text{sortie}} = -\vec{k}_{\text{entrée}}$$

Le photon repart **exactement en sens inverse**, quelle que soit l'incidence (dans l'ouverture du coin), avec un simple décalage latéral : l'écho revient vers la Terre.

### Q15
> [!INDICATION]
> Aller-retour à la vitesse c : t = 2d/c. Dans un milieu d'indice n > 1, la vitesse vaut c/n : que devient la distance calculée par c·t/2 ?

> [!INDICATION]
> Ordres de grandeur : d ≈ 3,84×10⁸ m et c ≈ 3,00×10⁸ m/s. Le trajet réel étant plus long que 2d/c, la distance c·t/2 est-elle surestimée ou sous-estimée ?

#### Solution
$$t = \frac{2d}{c} = \frac{2\times3{,}84\times10^{8}}{3{,}00\times10^{8}} \approx \boxed{2{,}56\ \text{s}}$$

Avec $n > 1$, $v = c/n < c$ : le trajet dure plus longtemps, donc $c\,t/2$ **surestime** la distance Terre-Lune.

### Q16
> [!INDICATION]
> Partir de PV = nRT avec n = m/M et ρ = m/V.

> [!INDICATION]
> Relier n, la masse m de gaz et la masse molaire M ; éliminer V entre les deux relations.

#### Solution
$$P = \frac{\rho}{\mathcal{M}}RT \ \Rightarrow\ \boxed{\rho(z) = \frac{\mathcal{M}P(z)}{RT}}$$

### Q17
> [!INDICATION]
> Atmosphère isotherme = équilibre statique dP/dz = −ρg combiné à l'équation d'état : résoudre l'équation différentielle en P.

> [!INDICATION]
> Loi de Gladstone : (n−1)/ρ est constant, donc n(z)−1 se déduit de n0−1 par le même facteur que ρ(z)/ρ0.

#### Solution
$\frac{\mathrm{d}P}{\mathrm{d}z} = -\frac{\mathcal{M}g}{RT}P$ donne $P(z) = P_0e^{-z/H}$ avec :

$$H = \frac{RT}{g\mathcal{M}} = \frac{8{,}31\times288}{9{,}81\times0{,}029} \approx \boxed{8{,}4\ \text{km}}$$

$$\rho(z) = \rho_0 e^{-z/H} \qquad n(z)-1 = (n_0-1)e^{-z/H} = \boxed{3{,}1\times10^{-4}e^{-z/H}}$$

avec $\rho_0 = \mathcal{M}P_0/(RT) \approx 1{,}2$ kg·m⁻³.

### Q18
> [!INDICATION]
> Le temps de traversée de l'atmosphère (épaisseur h ≫ H) vaut ∫ n(z) dz / c : calculer ∫₀^h (n(z)−1) dz ≈ (n0−1)H. En déduire l'écart entre c·t/2 et d.

#### Solution
Aller-retour : $t = \frac{2}{c}[d + \int_0^{h}(n(z)-1)\mathrm{d}z]$ et $\int_0^{h}e^{-z/H}\mathrm{d}z \approx H$ car $H \ll h$. Donc $c\,t/2 = d + (n_0-1)H$ :

$$\boxed{\delta d = (n_0-1)H = 3{,}1\times10^{-4}\times8{,}4\times10^{3} \approx 2{,}6\ \text{m}}$$

L'évaluation par $c\,t/2$ surestime la distance d'environ 2,6 m (le double, 5,2 m, sur le trajet aller-retour $c\,t$).

### Q19
> [!INDICATION]
> Écrire les quatre équations de Maxwell avec ρ_charge = 0 (plasma neutre) et j = −N e v. Quelle conséquence de div E = 0 sur k·E ?

> [!INDICATION]
> Dans ce plasma, quelle est la charge volumique nette, et quels porteurs assurent le courant (ions immobiles, électrons mobiles) ?

#### Solution
$$\vec{\nabla}\cdot\vec{E} = 0 \qquad \vec{\nabla}\cdot\vec{B} = 0 \qquad \vec{\nabla}\wedge\vec{E} = -\frac{\partial\vec{B}}{\partial t} \qquad \vec{\nabla}\wedge\vec{B} = \mu_0\vec{j} + \mu_0\varepsilon_0\frac{\partial\vec{E}}{\partial t}$$

L'onde est plane et **transverse** ($\vec{k}\cdot\vec{E} = 0$). Maxwell-Faraday donne $\vec{B} = \frac{k}{\omega}\,\vec{e_z}\wedge\vec{E}$ : $\vec{B}$ est transverse, orthogonal à $\vec{E}$, et $(\vec{e_z}, \vec{E}, \vec{B})$ est un trièdre direct.

### Q20
> [!INDICATION]
> Bilan des forces sur un électron : Lorentz (terme électrique + terme magnétique) et poids. Lesquels sont négligeables devant −eE ?

> [!INDICATION]
> Dans une onde électromagnétique, B ~ E/c : comparer v∧B à E pour v ≪ c. Le poids est-il du même ordre que eE ?

#### Solution
Poids négligeable ; collisions négligeables (plasma peu dense) ; $\lVert\vec{v}\wedge\vec{B}\rVert \sim (v/c)E \ll E$ car $B \sim E/c$ et $v \ll c$. On retient $\vec{F} \approx -e\vec{E}$.

### Q21
> [!INDICATION]
> PFD sur un électron en régime sinusoïdal forcé : iωmV = −eE. La densité de courant est j = −N e V.

#### Solution
$$i\omega m\vec{V} = -e\vec{E} \ \Rightarrow\ \vec{V} = \frac{ie}{m\omega}\vec{E}$$

$$\vec{j} = -Ne\vec{V} = \boxed{\alpha\vec{E}, \quad \alpha = -\frac{iNe^{2}}{m\omega}}$$

Conductivité complexe imaginaire pure, de partie imaginaire négative.

### Q22
> [!INDICATION]
> Prendre le rotationnel de la 3e équation de Maxwell, utiliser la 4e, l'identité rot(rot A) = grad(div A) − ΔA et div E = 0.

> [!INDICATION]
> Ne pas oublier le terme de courant j (4e équation de Maxwell) : le milieu est conducteur, ce n'est pas le vide.

#### Solution
$$\Delta\vec{E} - \frac{1}{c^{2}}\frac{\partial^{2}\vec{E}}{\partial t^{2}} = \mu_0\frac{\partial\vec{j}}{\partial t} = \boxed{\mu_0\alpha\frac{\partial\vec{E}}{\partial t}}$$

### Q23
> [!INDICATION]
> Onde plane e^{i(ωt−kz)} : remplacer Δ par −k² et ∂t par iω dans l'équation de Q22. Faire apparaître ω_p² = Ne²/(mε0).

#### Solution
$$k^{2} = \frac{\omega^{2}}{c^{2}} - i\omega\mu_0\alpha = \frac{\omega^{2}}{c^{2}} - \frac{\mu_0Ne^{2}}{m}$$

avec $\mu_0\varepsilon_0 = 1/c^{2}$ et $\omega_p^{2} = \frac{Ne^{2}}{m\varepsilon_0}$ :

$$\boxed{k^{2} = \frac{\omega^{2} - \omega_p^{2}}{c^{2}}}$$

### Q24
> [!INDICATION]
> Si ω < ω_p, que vaut k ? Quelle est la nature du filtre ? Condition sur λ dans le vide : λ < λ_p = 2πc/ω_p.

#### Solution
Pour $\omega < \omega_p$, $k$ est imaginaire pur : onde évanescente, **pas de propagation**. L'ionosphère est un **filtre passe-haut** de fréquence de coupure $f_p = \omega_p/2\pi$.

Avec $N = 10^{12}$ m⁻³ : $\omega_p \approx 5{,}6\times10^{7}$ rad/s, $\lambda_p = 2\pi c/\omega_p \approx 33$ m :

$$\boxed{\lambda < 33\ \text{m} \quad (f > 9\ \text{MHz})}$$

### Q25
> [!INDICATION]
> v_φ = ω/k et v_g = dω/dk à partir de la relation de dispersion. Exprimer en fonction de λ/λ_p.

> [!INDICATION]
> Pour un laser visible (λ ≈ 532 nm ≪ λ_p ≈ 33 m), que valent v_φ et v_g ? Laquelle sert à mesurer une distance ? Faut-il une correction ?

#### Solution
$$v_\phi = \frac{c}{\sqrt{1-(\lambda/\lambda_p)^{2}}} \qquad v_g = c\sqrt{1-(\lambda/\lambda_p)^{2}}$$

Avec $\lambda = 0{,}532\ \mu$m (lu pour l'impression « 0,532 nm » ; avec la valeur imprimée, $\lambda/\lambda_p \approx 1{,}6\times10^{-11}$ et la conclusion est la même), $\lambda/\lambda_p \approx 1{,}6\times10^{-8}$ :

$$\boxed{v_\phi \approx v_g \approx 3{,}00\times10^{8}\ \text{m}\cdot\text{s}^{-1}}$$

C'est la **vitesse de groupe** qui gouverne la propagation du signal (et de l'énergie) ; la correction relative $\sim \frac{1}{2}(\lambda/\lambda_p)^{2} \sim 10^{-16}$ est négligeable : **aucune correction** sur $d$.

> [!PIEGE]
> Ne pas confondre vitesse de phase (peut dépasser c) et vitesse de groupe (transport de l'information) : une mesure de temps de vol mesure v_g.

#### Compléments de cours — Partie I (champs, référentiels, ondes)

**Théorème de Gauss et analogie électro-gravitation.** Élec : $\oiint\vec{E}\cdot\mathrm{d}\vec{S} = Q_{\text{int}}/\varepsilon_0$ ; gravitation : $\oiint\vec{G}\cdot\mathrm{d}\vec{S} = -4\pi\mathcal{G}M_{\text{int}}$. Toute distribution à symétrie sphérique se comporte à l'extérieur comme un point au centre (Q1, Q3).

**Référentiels.** Un référentiel galiléen est un référentiel où le PFD s'applique sans force d'inertie. En pratique : Copernic (origine au barycentre du système solaire) ; géocentrique galiléen si durée $\ll 1$ an et taille $\ll D$ ; terrestre galiléen si de plus durée $\ll 1$ jour (Q4–Q6, Q8). Troisième loi de Kepler sur un cercle : $V = \sqrt{\mathcal{G}M/d}$, $T = 2\pi\sqrt{d^{3}/\mathcal{G}M}$ (Q10 ; Q7 par $2\pi/\Omega_L$).

**Marées et moment cinétique.** Couple de marée $\Gamma \propto -\sin(2\theta)$ ; théorème du moment cinétique sur l'axe : $J\,\mathrm{d}\Omega/\mathrm{d}t = \Gamma_z$ (Q12). Conservation de $J\Omega_T + \sigma_L$ avec $\sigma_L \propto \sqrt{d}$ : la Lune s'éloigne de $\approx 3{,}6$ cm/an (Q13).

**Atmosphère isotherme et optique.** Loi de Laplace atmosphérique $P = P_0e^{-z/H}$, $H = RT/(g\mathcal{M}) \approx 8{,}4$ km ; loi de Gladstone $(n-1)/\rho = \text{cste}$ ; un milieu d'indice $n$ ralentit la lumière ($v = c/n$), d'où une surestimation de $c\,t/2$ de $(n_0-1)H \approx 2{,}6$ m (Q15–Q18). Coin de miroirs : trois réflexions orthogonales inversent $\vec{k}$ (Q14).

**Ondes dans un plasma.** Équations de Maxwell avec $\vec{j} = \alpha\vec{E}$, $\alpha = -iNe^{2}/(m\omega)$ ; relation de dispersion $k^{2} = (\omega^{2}-\omega_p^{2})/c^{2}$ ; filtre passe-haut, $\lambda_p = 2\pi c/\omega_p \approx 33$ m pour $N = 10^{12}$ m⁻³ ; $v_\phi = \omega/k > c$, $v_g = \mathrm{d}\omega/\mathrm{d}k < c$, toutes deux $\approx c$ pour un laser visible (Q19–Q25).

## Partie II — On part vers la Lune (propulsion)

Cette partie applique la thermodynamique des gaz parfaits à l'écoulement dans une tuyère : définitions de l'écoulement (Q26), loi de Laplace et enthalpie (Q27–Q28), puis premier principe en système ouvert (Q29–Q31). **Rappels de cours** : évolution isentropique d'un gaz parfait $PV^{\gamma} = \text{cte}$ ; $H = U + PV = nC_PT$ avec $C_P = \frac{\gamma R}{\gamma-1}$ (par mole) ; premier principe pour un système ouvert en régime stationnaire : $h_e + c_e^{2}/2 = h_s + c_s^{2}/2$ (conservation de l'enthalpie totale le long d'une ligne de courant adiabatique) ; débit massique $D_m = \rho c A$.

### Q26
> [!INDICATION]
> Traduire chaque qualificatif : unidirectionnel (une seule variable d'espace, vitesse selon x), stationnaire (∂/∂t = 0), isentropique (entropie massique constante le long de l'écoulement). Pourquoi l'hypothèse isentropique est-elle raisonnable dans une tuyère ?

> [!INDICATION]
> Un écoulement rapide dans une tuyère échange-t-il de la chaleur avec l'extérieur ? Un écoulement sans choc ni frottement notable est-il réversible ?

#### Solution
- **Unidirectionnel** : en chaque section, les grandeurs sont uniformes et la vitesse est selon $\vec{e_x}$ ; l'écoulement ne dépend que de $x$.
- **Stationnaire** : $\partial/\partial t = 0$ en tout point.
- **Isentropique** : chaque particule évolue adiabatiquement et réversiblement ($s = \text{cte}$ le long de la trajectoire). Raisonnable car l'écoulement est rapide (adiabatique) et peu dissipatif (pas de choc).

### Q27
> [!INDICATION]
> Loi de Laplace : P V^γ = cte. La combiner avec PV = nRT pour relier T et P.

> [!INDICATION]
> Éliminer V entre PV^γ = cte et PV = nRT pour obtenir une relation entre T et P.

#### Solution
$$
\begin{aligned}
PV^{\gamma} &= \text{constante} \\
T\,V^{\gamma-1} &= \text{constante} \\
T\,P^{\frac{1-\gamma}{\gamma}} &= \text{constante}
\end{aligned}
$$

### Q28
> [!INDICATION]
> H = U + PV ; pour un gaz parfait dH = C_P dT, avec les capacités de la quantité n : C_P − C_V = nR, avec γ = C_P/C_V.

> [!INDICATION]
> Exprimer C_P en fonction de nR et de γ, puis H en fonction de n, R, T et γ.

#### Solution
$$H = C_PT = \boxed{\frac{n\gamma R}{\gamma-1}T}\ \text{(à une constante additive près)}$$

### Q29
> [!INDICATION]
> Système fermé suivi entre t et t+dt : il reçoit à l'entrée le volume v_e D_m dt sous P_e, et cède à la sortie v_s D_m dt sous P_s. Travail reçu = P_e v_e D_m dt − P_s v_s D_m dt.

> [!INDICATION]
> En régime stationnaire, le débit massique D_m est le même en toute section : pourquoi ?

#### Solution
$$\boxed{\delta W = D_m\,\mathrm{d}t\,(P_ev_e - P_sv_s)}$$

### Q30
> [!INDICATION]
> Premier principe sur le système fermé, adiabatique : variation d'énergie interne + cinétique = travail reçu. Faire apparaître les enthalpies h = u + Pv. Pour le débit : D_m = ρ c A avec v = 1/ρ.

#### Solution
En régime stationnaire, la partie commune P'Q'RS garde la même énergie entre $t$ et $t+\mathrm{d}t$ : la variation d'énergie du système fermé se réduit à celle de la masse $D_m\mathrm{d}t$ sortie moins celle de la masse $D_m\mathrm{d}t$ entrée. Premier principe, avec $\delta Q = 0$ et le travail de Q29 :

$$D_m\,\mathrm{d}t\left[\left(u_s + \frac{c_s^{2}}{2}\right) - \left(u_e + \frac{c_e^{2}}{2}\right)\right] = D_m\,\mathrm{d}t\,(P_ev_e - P_sv_s)$$

Avec $h = u + Pv$ :

$$\boxed{h_e + \frac{c_e^{2}}{2} = h_s + \frac{c_s^{2}}{2}}$$

$$\boxed{D_m = \rho(x)c(x)A(x) = \frac{A(x)c(x)}{v(x)}}$$

> [!METHODE]
> En régime stationnaire adiabatique, c'est l'enthalpie totale h + c²/2 qui se conserve le long de la tuyère — c'est le résultat central de la propulsion par tuyère.

### Q31
> [!INDICATION]
> c_e négligé : c_s²/2 = h_e − h_s = c_p(T_e − T_s). Utiliser la loi de Laplace pour T_s/T_e et C² = γRT_e/M.

> [!INDICATION]
> Application numérique : P_s/P_e = 1/80 et (γ−1)/γ = 0,286 pour γ = 1,4 ; calculer (1/80)^0,286 avant de conclure.

#### Solution
$$\boxed{\frac{c_s^{2}}{2} = \frac{C^{2}}{\gamma-1}\left[1 - \left(\frac{P_s}{P_e}\right)^{\frac{\gamma-1}{\gamma}}\right]}$$

soit :

$$\left(\frac{c_s}{C}\right)^{2} = \frac{2}{\gamma-1}\left[1 - \left(\frac{P_s}{P_e}\right)^{\frac{\gamma-1}{\gamma}}\right]$$

Avec $P_e = 80$ bar, $P_s = 1$ bar, $\gamma = 1{,}4$ : $(1/80)^{0{,}286} \approx 0{,}286$, donc

$$\boxed{\frac{c_s}{C} = \sqrt{5\times0{,}714} \approx 1{,}9}$$

Écoulement **supersonique** en sortie.

#### Compléments de cours — Partie II (thermodynamique des écoulements)

**Écoulement isentropique d'un gaz parfait.** Adiabatique réversible : $PV^{\gamma} = \text{cte}$, $TV^{\gamma-1} = \text{cte}$, $TP^{(1-\gamma)/\gamma} = \text{cte}$ (Q27). L'enthalpie de $n$ moles vaut $H = C_PT = \frac{n\gamma R}{\gamma-1}T$ (Q28). La vitesse du son vaut $C = \sqrt{\gamma RT/\mathcal{M}}$.

**Premier principe en système ouvert.** Pour un système fermé suivi dans son mouvement entre deux sections, le travail des forces de pression fait intervenir les volumes massiques d'entrée et de sortie : $\delta W = D_m\mathrm{d}t(P_ev_e - P_sv_s)$ (Q29). En régime permanent adiabatique, il en résulte la conservation de l'enthalpie totale le long de la tuyère : $h_e + c_e^{2}/2 = h_s + c_s^{2}/2$ (Q30). Le débit massique se conserve : $D_m = \rho cA = Ac/v$. En négligeant l'énergie cinétique d'entrée, on obtient la vitesse de sortie $c_s^{2} = 2c_pT_e[1-(P_s/P_e)^{(\gamma-1)/\gamma}]$, d'où $\frac{c_s}{C} = \sqrt{\frac{2}{\gamma-1}[1-(P_s/P_e)^{(\gamma-1)/\gamma}]} \approx 1{,}9$ pour une détente de 80 bar à 1 bar avec $\gamma = 1{,}4$ (Q31) : l'écoulement est supersonique en sortie, ce qui est le régime cherché pour une tuyère propulsive.

## Partie III — On vit sur la Lune

Cette partie mêle chimie (structure de la matière, thermodynamique chimique, électrochimie) et informatique (SQL, Python). **Rappels de cours** : écriture des configurations électroniques, valence ; maille cubique faces centrées (4 atomes/maille) et structure diamant (8 atomes, coordinence 4) ; enthalpie et entropie standard de réaction à partir des données de formation, avec changement d'état ($\Delta_{\text{fus}}H/T_{\text{fus}}$ pour l'entropie) ; $\Delta_rG^{\circ} = -RT\ln K^{0}$, $K^{0}$ en activités (solides = 1, gaz = $P/P^{0}$) ; électrolyse de l'eau (cathode : réduction, anode : oxydation, 4 e⁻ par O₂) ; clés primaires et jointures en SQL.

**III.1 — Composition chimique du sol lunaire**

### Q32
> [!INDICATION]
> Écrire les configurations électroniques à partir de Z ; compter les électrons de la couche externe. Quelle colonne de la classification pour Si ?

> [!INDICATION]
> La couche de valence est la couche de numéro quantique principal n le plus élevé ; la colonne du tableau périodique est donnée par le nombre d'électrons de valence pour les éléments des blocs s et p.

#### Solution
Si ($Z=14$) : $1s^{2}2s^{2}2p^{6}3s^{2}3p^{2}$ (valence $3s^{2}3p^{2}$, 4 électrons). O ($Z=8$) : $1s^{2}2s^{2}2p^{4}$ (valence $2s^{2}2p^{4}$, 6 électrons). **Valence principale du Si : 4**. Même colonne (14) : **carbone C** (ou Ge, Sn, Pb).

### Q33
> [!INDICATION]
> Écrire la masse molaire moyenne comme moyenne des masses isotopiques pondérées par les abondances ; deux inconnues, deux équations (somme des abondances = 1).

> [!INDICATION]
> Poser x l'abondance de ²⁹Si ; celle de ³⁰Si vaut 1 − 0,9323 − x, et la masse molaire de la silice s'obtient ensuite avec M(O) = 16,0 g/mol.

#### Solution
Avec $x + y = 0{,}0677$ et $28{,}1 = 0{,}9323\times28 + 29x + 30y$ :

$$\boxed{{}^{29}\mathrm{Si} \approx 3{,}54\ \% \qquad {}^{30}\mathrm{Si} \approx 3{,}23\ \%}$$

$$\boxed{M(\mathrm{SiO_2}) = 28{,}1 + 2\times16{,}0 = 60{,}1\ \text{g}\cdot\text{mol}^{-1}}$$

### Q34
> [!INDICATION]
> Compter les atomes d'une maille cfc (sommets, faces), ajouter la moitié des sites tétraédriques. La coordinence est le nombre de plus proches voisins. Pour a : masse de la maille = ρ a³.

> [!INDICATION]
> Une maille cfc contient 4 atomes ; il y a 8 sites tétraédriques par maille. Masse d'un atome : M/N_A.

#### Solution
Maille cfc : $8\times\frac{1}{8} + 6\times\frac{1}{2} = 4$ atomes ; sites tétraédriques : 8, occupés pour moitié : 4 atomes, aux centres de quatre des huit petits cubes d'arête $a/2$ pris en alternance, soit $(\frac14,\frac14,\frac14)$, $(\frac34,\frac34,\frac14)$, $(\frac34,\frac14,\frac34)$, $(\frac14,\frac34,\frac34)$ en unités de $a$ (schéma : ces quatre atomes, plus ceux des sommets et des centres des faces). Chaque atome a quatre plus proches voisins à $a\sqrt{3}/4$. Total :

$$\boxed{8\ \text{atomes par maille}, \quad \text{coordinence } 4}$$

$$a = \left(\frac{8M}{N_A\rho}\right)^{1/3} = \left(\frac{8\times28{,}1\times10^{-3}}{6{,}02\times10^{23}\times2\,330}\right)^{1/3} \approx \boxed{5{,}43\times10^{-10}\ \text{m} = 0{,}543\ \text{nm}}$$

**III.2 — Production de dioxygène à partir du sol**

### Q35
> [!INDICATION]
> Δ_rH°(1) = Δ_fH°(Si) + Δ_fH°(O2) − Δ_fH°(SiO2). Attention au changement d'état de Si à 1683 K : Δ_fH°(Si,l) = Δ_fusH.

> [!INDICATION]
> L'enthalpie standard de formation d'un corps simple (O2 gaz) est nulle.

#### Solution
$T < 1683$ K : $\Delta_rH^{\circ}(1) = 0 + 0 + 910 = \boxed{+910\ \text{kJ}\cdot\text{mol}^{-1}}$.

$1683 < T < 1883$ K : $\Delta_rH^{\circ}(1) = 46 + 0 + 910 = \boxed{+956\ \text{kJ}\cdot\text{mol}^{-1}}$.

Réaction fortement **endothermique** (signe + défavorable).

### Q36
> [!INDICATION]
> Δ_rS°(1) = S°(Si) + S°(O2) − S°(SiO2). Pour Si liquide, ajouter Δ_fusH/T_fus à S°(Si,s).

> [!INDICATION]
> Lors d'une fusion à T_fus, l'entropie molaire augmente de Δ_fusH/T_fus (changement d'état réversible à T et P fixées : ΔS = ΔH/T).

#### Solution
$T < 1683$ K : $\Delta_rS^{\circ}(1) = 19 + 205 - 40 = \boxed{+184\ \text{J}\cdot\text{K}^{-1}\cdot\text{mol}^{-1}}$.

$1683 < T < 1883$ K : $S^{\circ}(\mathrm{Si,l}) = 19 + 46\,000/1683 \approx 46{,}3$, donc $\Delta_rS^{\circ}(1) \approx \boxed{+211\ \text{J}\cdot\text{K}^{-1}\cdot\text{mol}^{-1}}$.

Signe + : une mole de gaz est formée à partir de phases condensées, le désordre augmente.

### Q37
> [!INDICATION]
> Δ_rG° = Δ_rH° − TΔ_rS° dans le domaine 1683–1883 K. K° = exp(−Δ_rG°/RT) à 1880 K. Pour P_O2 à l'équilibre : K° = P_O2/P° (solides d'activité 1).

> [!INDICATION]
> R = 8,31 J·K⁻¹·mol⁻¹ ; P° = 1 bar. Vérifier que Δ_rG° reste positif à 1880 K.

#### Solution
$$\Delta_rG^{\circ}(1)(T) = 956 - 0{,}211\,T\ \text{(kJ/mol)}$$

À 1880 K : $\Delta_rG^{\circ} \approx 558$ kJ/mol, $\ln K^{0} \approx -35{,}7$ :

$$\boxed{K^{0} \approx 3\times10^{-16} \qquad P_{\mathrm{O_2}} = K^{0}P^{0} \approx 3\times10^{-16}\ \text{bar}}$$

Pression négligeable.

### Q38
> [!INDICATION]
> Respiration humaine : il faut P_O2 de l'ordre de la pression partielle dans l'air (0,21 bar), donc k = P_O2/P° ≈ 0,21. Dans le domaine 1883–2503 K, Δ_rG° reste-t-il assez faible pour atteindre ce k ?

#### Solution
$$\boxed{k \approx 0{,}21}$$

Dans $1883 < T < 2503$ K, $\Delta_rG^{\circ} = 948 - 0{,}205T \geq 435$ kJ/mol, donc $K^{0} \leq e^{-20{,}9} \approx 8\times10^{-10} \ll 0{,}21$ : **non, impossible dans ce domaine**.

### Q39
> [!INDICATION]
> Résoudre Δ_rG°(T) = −RT ln k dans les deux derniers domaines (2503–2628 K et T > 2628 K) ; seule la solution située dans le domaine convient. Quelles sont les formes des composés à cette température (comparer aux températures d'ébullition du tableau) ?

#### Solution
$\Delta_rG^{\circ} = -RT\ln(0{,}21) \approx 0{,}0130\,T$ (kJ/mol).

- Domaine 2503–2628 K : $T \approx 4370$ K, hors domaine.
- Domaine $T > 2628$ K : $1237 - 0{,}315T = 0{,}0130T$ donne $\boxed{T \approx 3770\ \text{K}}$.

À 3770 K, SiO₂ (éb. 2503 K) et Si (éb. 2628 K) sont **gazeux** : tous les composés sont en phase vapeur. **La méthode n'est pas pertinente** : il faudrait vaporiser le sol lunaire.

> [!PIEGE]
> Toujours vérifier que la température trouvée appartient bien au domaine de validité de l'expression de Δ_rG° utilisée.

### Q40
> [!INDICATION]
> Neutralité : 2x + 3y = 4n. Chercher la plus petite solution entière positive pour n = 2 puis n = 3. Pour le bilan, poser les coefficients et équilibrer élément par élément (Ca, Al, Si, C, H, O).

> [!INDICATION]
> Pour le bilan, poser CaAl₂Si₂O₈ + a CO₂ + b H₂O → c CaCO₃ + d Al₂Si₂O₅(OH)₄ et équilibrer Ca, Al, Si, puis C, H, O.

#### Solution
$n=2$ : $2x+3y=8$ → $\boxed{x=1, y=2}$. $n=3$ : $2x+3y=12$ → $\boxed{x=3, y=2}$.

Bilan (anorthite) :

$$\boxed{\mathrm{CaAl_2Si_2O_8 + CO_2 + 2H_2O \to CaCO_3 + Al_2Si_2O_5(OH)_4}}$$

(vérifié élément par élément : Ca 1=1, Al 2=2, Si 2=2, C 1=1, H 4=4, O 12=12).

**III.3 — Sources d'eau et production de dioxygène par électrolyse**

### Q41
> [!INDICATION]
> Loi des gaz parfaits pour q = PV/(RT) par minute et par personne ; multiplier par 4 personnes et par la durée en minutes ; électrolyse 2H2O → 2H2 + O2 (stœchiométrie 2 pour l'eau et 2 pour H2, par O2).

> [!INDICATION]
> Convertir les unités : 1 bar = 10⁵ Pa, 1,6 L = 1,6×10⁻³ m³, 20 °C = 293 K.

#### Solution
$$q = \frac{10^{5}\times1{,}6\times10^{-3}}{8{,}31\times293} \approx 6{,}6\times10^{-2}\ \text{mol/min/personne}$$

Durée : $182\times1440 = 2{,}6208\times10^{5}$ min. O₂ total : $n_{\mathrm{O_2}} = 4q\times2{,}6208\times10^{5} \approx 6{,}89\times10^{4}$ mol.

$$\boxed{m_{\mathrm{H_2O}} = 2n_{\mathrm{O_2}}\times18\ \text{g} \approx 2{,}5\times10^{3}\ \text{kg}}$$

$$\boxed{m_{\mathrm{H_2}} = 2n_{\mathrm{O_2}}\times2\ \text{g} \approx 276\ \text{kg} \ (V \approx 3{,}4\times10^{3}\ \text{m}^{3}\ \text{à 1 bar, 20 °C})}$$

> [!PIEGE]
> Ne pas oublier le facteur 4 (habitants) et la stœchiométrie ×2 pour l'eau comme pour H₂ (2 H₂O → 2 H₂ + O₂) ; convertir les jours en minutes (182 × 24 × 60).

### Q42
> [!INDICATION]
> Cathode = réduction (H2O → H2), anode = oxydation (H2O → O2). Choix énergétique = minimiser les surtensions : comparer Pt/graphite à l'anode et Pt/fer à la cathode. Cellule : U = E_a − E_c + η_a + |η_c| + RI.

> [!INDICATION]
> 4 électrons par O2 (n = It/4F) ; puissance P = UI ; énergie totale = U × 4F × n_O2 (indépendante de I).

#### Solution
a) Cathode : $2\mathrm{H}^{+} + 2e^{-} \to \mathrm{H_2}$ en milieu acide ($E^{0} = 0{,}00$ V) ; anode : $2\mathrm{H_2O} \to \mathrm{O_2} + 4\mathrm{H}^{+} + 4e^{-}$ ($E^{0} = 1{,}23$ V). Choix optimal : **platine aux deux électrodes** (surtensions 0,5 V et −0,07 V).

b) Allure i–E : branche cathodique pour $E \lesssim -0{,}07$ V, branche anodique pour $E \gtrsim 1{,}73$ V ; entre les deux, courant résiduel. Tension minimale de cellule (Pt) : $U_{\min} = 1{,}23 + 0{,}5 + 0{,}07 = 1{,}80$ V.

c) Avec $U = 3{,}8$ V et $R = 50\ \Omega$ :

$$I = \frac{3{,}8-1{,}8}{50} = \boxed{0{,}040\ \text{A}}$$

$$q_{\mathrm{O_2}} = \frac{I\times60}{4F} \approx \boxed{6{,}2\times10^{-6}\ \text{mol/min}}$$

$$P_{\min} = UI = \boxed{0{,}152\ \text{W}}$$

$$E = U\times4F\times n_{\mathrm{O_2}} = 3{,}8\times4\times96\,500\times6{,}89\times10^{4} \approx \boxed{1{,}0\times10^{11}\ \text{J} \approx 2{,}8\times10^{4}\ \text{kWh}}$$

**III.4 — Composition physique du sol lunaire (informatique)**

### Q43
> [!INDICATION]
> Clé primaire = attribut (ou groupe d'attributs) identifiant chaque ligne de façon unique. Compter : 258 sites ; mesures toutes les 10 min de 0:00 à 23:50 = 144 par jour et par site ; deux dates.

> [!INDICATION]
> De 0:00 à 23:50 par pas de 10 min, combien de mesures par jour et par site ? Combien de dates dans la base simplifiée (14/06/1927 et 27/10/1939) ?

#### Solution
`Tobservatoire` : clé primaire **`id`**. `Tintensite` : clé primaire composite (**`idobservatoire`, `date`, `heure`**). Nombre de lignes : `Tobservatoire` = **258** ; `Tintensite` = $258\times2\times144 = \boxed{74\,304}$.

### Q44
> [!INDICATION]
> SELECT ... FROM ... WHERE pour la première requête ; JOIN des deux tables sur idobservatoire + filtres sur nom, date, heure pour la seconde.

> [!INDICATION]
> Pour la seconde requête, joindre Tintensite et Tobservatoire sur l'identifiant du site, puis filtrer sur le nom, la date et l'heure.

#### Solution
```sql
SELECT latitude, longitude
FROM Tobservatoire
WHERE nom = 'Mont Wilson';
```

```sql
SELECT Tintensite.intensite
FROM Tintensite
JOIN Tobservatoire ON Tintensite.idobservatoire = Tobservatoire.id
WHERE Tobservatoire.nom = 'Mont Wilson'
  AND Tintensite.date = '27/10/1939'
  AND Tintensite.heure = '09:20:00';
```

### Q45
> [!INDICATION]
> data est une liste de triplets [date, heure, intensite] : extraire l'intensité (indice 2). Pour le graphique, convertir l'heure '08:10:00' en nombre d'heures (partie entière + minutes/60), filtrer la date et la fenêtre 8 h–13 h, puis plot() et show().

#### Solution
```python
flux = [ligne[2] for ligne in data]
```

Extraits de `flux` de 8 h 00 à 13 h 00 (indices 48 à 78, une mesure toutes les 10 min) et tracé :

```python
import matplotlib.pyplot as plt

extrait = flux[48:79]
temps = [8 + k / 6 for k in range(len(extrait))]
plt.plot(temps, extrait)
plt.show()
```

Variante qui relit l'heure de chaque ligne de `data` :

```python
import matplotlib.pyplot as plt

heures = []
valeurs = []
for ligne in data:
    date, heure, intensite = ligne
    if date == '27/10/1939':
        h = int(heure[0:2]) + int(heure[3:5]) / 60.0
        if 8.0 <= h <= 13.0:
            heures.append(h)
            valeurs.append(intensite)

plt.plot(heures, valeurs)
plt.xlabel('temps (h)')
plt.ylabel('intensite (W.m-2)')
plt.show()
```

> [!PIEGE]
> heure est une chaîne '08:10:00' : la convertir en float (heures décimales) avant de tracer, sinon l'axe des temps est illisible.

**III.5 — Déplacements sur la Lune**

### Q46
> [!INDICATION]
> Vitesse de libération v_lib = √(2GM/R) : comparer Terre et Lune. Comparer v_lib,L aux vitesses thermiques des molécules (quelques centaines de m/s à ~300–400 K) : que devient la queue de la distribution de Maxwell ?

> [!INDICATION]
> Vitesses thermiques à 300–400 K : v_therm ~ √(3RT/M) de l'ordre de quelques centaines de m/s pour N₂. Que dire du rapport v_lib²/v_therm² pour la Lune et pour la Terre ?

#### Solution
$$v_{\text{lib},T} = \sqrt{\frac{2\mathcal{G}m_T}{R_T}} \approx 11{,}2\ \text{km/s} \qquad v_{\text{lib},L} = \sqrt{\frac{2\mathcal{G}m_L}{R_L}} \approx 2{,}4\ \text{km/s}$$

La vitesse de libération lunaire est ~5 fois plus faible et ne vaut qu'environ 5 fois la vitesse quadratique moyenne de N₂ (≈ 0,5 km/s vers 300 K), contre plus de 20 fois sur Terre : la queue de Maxwell dépasse $v_{\text{lib},L}$, les molécules s'échappent au fil du temps géologique (vent solaire aidant). **Pas d'atmosphère sur la Lune** → scaphandre indispensable.

### Q47
> [!INDICATION]
> g_L ≈ g_T/6 (Q3c). Hauteur d'un saut h = v₀²/(2g) et durée 2v₀/g : que deviennent-elles quand g est divisé par 6 ? Et la friction disponible μmg pour marcher ?

> [!INDICATION]
> La friction maximale vaut μN = μmg : que devient-elle quand g est divisé par 6 ? Quel mode de déplacement devient alors le plus efficace ?

#### Solution
Avec $g_L \approx g_T/6$, une même impulsion donne des bonds 6 fois plus hauts et 6 fois plus longs, tandis que la friction disponible ($\mu mg$) est 6 fois plus faible : marcher est inefficace, on se déplace **en bonds**.

#### Compléments de cours — Partie III (chimie, électrochimie, informatique)

**Structure de la matière.** Configuration électronique, électrons de valence, valence (Si : 4). Structure diamant : maille cfc + moitié des sites tétraédriques, 8 atomes/maille, coordinence 4, $a^{3} = 8M/(N_A\rho)$ (Q32–Q34).

**Thermodynamique chimique.** $\Delta_rH^{\circ} = \sum\nu_i\Delta_fH^{\circ}_i$, $\Delta_rS^{\circ} = \sum\nu_iS^{\circ}_i$ ; changement d'état : $\Delta_fH^{\circ}(\text{l}) = \Delta_fH^{\circ}(\text{s}) + \Delta_{\text{fus}}H$, $S^{\circ}(\text{l}) = S^{\circ}(\text{s}) + \Delta_{\text{fus}}H/T_{\text{fus}}$ (Q35–Q36). $\Delta_rG^{\circ}(T) = \Delta_rH^{\circ} - T\Delta_rS^{\circ}$, $K^{0} = e^{-\Delta_rG^{\circ}/RT}$, activités : solide pur = 1, gaz = $P/P^{0}$ (Q37–Q39). Ici la réaction $\mathrm{SiO_2 = Si + O_2}$ est très endothermique ; elle ne fournit du O₂ respirable (0,21 bar) qu'à $T \approx 3770$ K où tout est vaporisé.

**Électrolyse de l'eau.** Cathode (réduction) : $\mathrm{H_2O/H_2}$ ($E^{0} = 0$ V) ; anode (oxydation) : $\mathrm{O_2/H_2O}$ ($E^{0} = 1{,}23$ V) ; 4 e⁻ par O₂ ; tension de cellule $U = 1{,}23 + \eta_a + |\eta_c| + RI$ ; énergie $E = UIt = UQ$ (Q41–Q42).

**Bases de données et Python.** Clé primaire = unicité des lignes ; clé composite (idobservatoire, date, heure) pour les mesures. SQL : SELECT/WHERE, JOIN. Python : liste en compréhension, découpage de chaînes (`heure[0:2]`, `heure[3:5]`), conversion en heures décimales, `matplotlib.pyplot.plot` + `show` (Q43–Q45).

## Bilan

**Méthodes à retenir** :

- **Gauss et analogie électro-gravitation** : symétrie sphérique → champ radial, sphère de Gauss ; Gauss gravitation avec $-4\pi\mathcal{G}$ ; sphère de masse équivalente à un point au centre (Q1–Q3).
- **Mécanique céleste simplifiée** : référentiels galiléens et forces d'inertie ; Kepler sur le cercle ($V = \sqrt{\mathcal{G}M/d}$, $T \approx 27$ j) ; théorème du moment cinétique pour le freinage par marées ($\mathrm{d}\Omega/\mathrm{d}t = -K/J$) ; conservation de $J\Omega + \sigma_L$ → éloignement de la Lune ≈ 3,6 cm/an (Q4–Q13).
- **Télémétrie laser et ondes** : coin de miroirs (k → −k) ; atmosphère isotherme ($H = RT/g\mathcal{M}$, surestimation $(n_0-1)H \approx 2{,}6$ m) ; plasma : $k^{2} = (\omega^{2}-\omega_p^{2})/c^{2}$, passe-haut $\lambda_p \approx 33$ m, $v_\phi \approx v_g \approx c$ en optique (Q14–Q25).
- **Propulsion** : loi de Laplace, $h + c^{2}/2 = \text{cte}$ en tuyère adiabatique, $c_s/C = \sqrt{\frac{2}{\gamma-1}[1-(P_s/P_e)^{(\gamma-1)/\gamma}]} \approx 1{,}9$ (Q26–Q31).
- **Chimie lunaire** : maille diamant (8 atomes, coordinence 4, $a \approx 0{,}543$ nm) ; réaction (1) endothermique ($+910$ à $+956$ kJ/mol), $K^{0}(1880\ \text{K}) \approx 3\times10^{-16}$, irréaliste (il faudrait ~3770 K) ; électrolyse Pt/Pt : $I = 40$ mA, $P = 0{,}152$ W, $E \approx 10^{11}$ J pour 4 personnes/6 mois (Q32–Q42).
- **SQL/Python** : clés (id ; triplet composite), SELECT/WHERE/JOIN, conversion heure → décimal, `plot`/`show` (Q43–Q45).
- **Déplacements** : $v_{\text{lib},L} \approx 2{,}4$ km/s ≪ $v_{\text{lib},T} \approx 11{,}2$ km/s → pas d'atmosphère ; $g/6$ → déplacements en bonds (Q46–Q47).

**Pré-requis à revoir** : théorème de Gauss et symétries, référentiels non galiléens et forces d'inertie, lois de Kepler et moment cinétique, équations de Maxwell et relation de dispersion, thermodynamique des gaz parfaits (Laplace, enthalpie) et des réactions, électrochimie (électrolyse, surtensions), bases de données SQL et bases de Python/matplotlib.

**Questions classiques transposables** : Q1/Q3 (Gauss sphère chargée/masse), Q10 (Kepler circulaire), Q12–Q13 (moment cinétique + conservation), Q17–Q18 (atmosphère isotherme), Q21–Q24 (plasma, passe-haut), Q30–Q31 (tuyère, premier principe ouvert), Q37–Q39 ($K^{0}$ et température), Q42 (électrolyse avec surtensions), Q43–Q45 (SQL/Python), Q46 (vitesse de libération).