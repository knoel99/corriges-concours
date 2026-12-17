# CCINP MP — Physique-chimie 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/ba78c0d7e98c594c87cc0099cf532260a3394dbc#diff-fc9ef30d362de13e38238f86f112d7be71120754d1f3c270461f63664d9dc8c7) |

## Présentation du sujet

Épreuve spécifique de Physique-Chimie du concours CCINP, filière MP, session 2018 (mercredi 2 mai, 8 h – 12 h, calculatrices autorisées). Le sujet, intitulé « Objectif Lune », comporte **trois parties totalement indépendantes** et **47 questions** :

- **Partie I — On vise la Lune (Q1 à Q25)** : théorème de Gauss et analogie électrostatique/gravitation (Q1–Q3) ; référentiels, mouvement de la Lune, marées et ralentissement de la rotation terrestre (Q4–Q13) ; télémétrie laser, atmosphère isotherme et propagation dans l'ionosphère (Q14–Q25) ;
- **Partie II — On part vers la Lune (Q26 à Q31)** : écoulement unidirectionnel, stationnaire et isentropique dans une tuyère, premier principe en système ouvert, vitesse d'éjection d'un gaz parfait ;
- **Partie III — On vit sur la Lune (Q32 à Q47)** : chimie du silicium et du sol lunaire (Q32–Q40), électrolyse de l'eau (Q41–Q42), bases de données SQL et Python (Q43–Q45), vitesse de libération et déplacements sur la Lune (Q46–Q47).

**Remarque sur l'énoncé** : les figures du sujet ne sont pas reproduites. En Q25, l'énoncé imprime $\lambda = 0{,}532$ nm pour le laser ; la valeur réelle est 532 nm, sans effet sur les conclusions.

## Partie I — On vise la Lune

**I.1 — Symétrie sphérique et champ gravitationnel**

### Q1
#### Solution
La distribution étant à symétrie sphérique de centre C, le champ en M ne dépend que de $r = CM$ et est radial (tout plan passant par C et M est plan de symétrie, et toute rotation autour de C laisse la distribution invariante) :

$$\vec{E}(M) = E(r)\,\vec{e_r}$$

Appliquons le théorème de Gauss à la sphère de rayon $r$ centrée en C, surface sur laquelle $E(r)$ est uniforme et normale :

$$4\pi r^{2} E(r) = \frac{Q_{\text{int}}}{\varepsilon_0}$$

Pour $r \geq R$, $Q_{\text{int}} = Q$ :

$$\boxed{\vec{E}(M) = \frac{Q}{4\pi\varepsilon_0 r^{2}}\,\vec{e_r}}$$

Pour $r \leq R$, $Q_{\text{int}} = \rho\,\frac{4}{3}\pi r^{3} = Q\,\frac{r^{3}}{R^{3}}$ :

$$\boxed{\vec{E}(M) = \frac{Q\,r}{4\pi\varepsilon_0 R^{3}}\,\vec{e_r}}$$

Le champ est continu en $r = R$ et nul en C.

### Q2
#### Solution
Avec $r = PP'$ et $\vec{e_r} = \overrightarrow{PP'}/r$, la force de gravitation exercée par la masse $m$ placée en P sur la masse $m'$ placée en P' est :

$$\vec{F}_{\text{grav}} = -\frac{\mathcal{G}\,m\,m'}{r^{2}}\,\vec{e_r}$$

La force électrostatique exercée par la charge $q$ placée en P sur la charge $q'$ placée en P' est :

$$\vec{F}_{\text{élec}} = \frac{q\,q'}{4\pi\varepsilon_0 r^{2}}\,\vec{e_r}$$

Les deux lois sont analogues, à la correspondance près $\mathcal{G} \leftrightarrow -\frac{1}{4\pi\varepsilon_0}$ et masse $\leftrightarrow$ charge (le signe moins de la gravitation traduit le caractère toujours attractif).

### Q3
#### Solution
a) Par analogie avec le théorème de Gauss en électrostatique, le théorème de Gauss pour la gravitation s'écrit :

$$\oiint_{S} \vec{G}\cdot\mathrm{d}\vec{S} = -4\pi\mathcal{G}\,M_{\text{int}}$$

À l'extérieur d'une distribution à symétrie sphérique de masse totale $m$, le champ est le même que celui d'une **masse ponctuelle $m$ placée au centre C**.

b) Par symétrie, en C les contributions de deux éléments opposés s'annulent :

$$\vec{G}(C) = \vec{0}$$

En un point M extérieur, avec $r = CM$ et $\vec{e_r} = \overrightarrow{CM}/r$ :

$$\boxed{\vec{G}(M) = -\frac{\mathcal{G}\,m}{r^{2}}\,\vec{e_r} = -\frac{\mathcal{G}\,m}{r^{3}}\,\overrightarrow{CM}}$$

c) À la surface de la Lune ($m_L = 7{,}34\times10^{22}$ kg, $R_L = 1{,}75\times10^{6}$ m) :

$$g_L = \frac{\mathcal{G} m_L}{R_L^{2}} = \frac{6{,}67\times10^{-11}\times7{,}34\times10^{22}}{(1{,}75\times10^{6})^{2}} \approx 1{,}60\ \text{m}\cdot\text{s}^{-2}$$

À la surface de la Terre :

$$g_T = \frac{\mathcal{G} m_T}{R_T^{2}} = \frac{6{,}67\times10^{-11}\times5{,}98\times10^{24}}{(6{,}37\times10^{6})^{2}} \approx 9{,}83\ \text{m}\cdot\text{s}^{-2}$$

$$\boxed{\frac{g_L}{g_T} = \frac{m_L}{m_T}\left(\frac{R_T}{R_L}\right)^{2} \approx \frac{1}{6{,}1}}$$

Le champ de gravitation à la surface de la Lune vaut environ **le sixième** de celui à la surface de la Terre.

**I.2 — Effets de ralentissement et de modification de la distance Terre-Lune**

### Q4
#### Solution
- **Référentiel de Copernic $R_O$** : origine O, centre de masse du système solaire ; axes dirigés vers des étoiles lointaines considérées comme fixes. Il est supposé **galiléen**.
- **Référentiel géocentrique $R_T$** : origine T (centre de la Terre), axes parallèles à ceux de $R_O$ (les axes ne tournent pas) ; mouvement de translation par rapport à $R_O$.
- **Référentiel terrestre $R_T^{*}$** : origine T, axes liés à la Terre et tournant avec elle à la vitesse $\Omega_T\vec{e_z}$.
- **Référentiel sélénocentrique $R_L$** : origine L (centre de la Lune), axes parallèles à ceux de $R_O$.

### Q5
#### Solution
La Terre fait un tour sur elle-même en un jour sidéral $T_j \approx 86\,164$ s par rapport aux étoiles fixes, d'où :

$$\Omega_T \approx \frac{2\pi}{T_j} = \frac{2\pi}{86\,164} \approx 7{,}29\times10^{-5}\ \text{rad}\cdot\text{s}^{-1}$$

ce qui justifie l'ordre de grandeur annoncé.

### Q6
#### Solution
Le référentiel géocentrique $R_T$ est galiléen si l'accélération de son origine T dans $R_O$ est négligeable, c'est-à-dire en pratique si la durée de l'étude est très petite devant la période de révolution de la Terre autour du Soleil (1 an) et si les dimensions du système étudié sont petites devant $D$ : l'attraction du Soleil est alors quasiment la même en T et sur le système (effets de marée négligeables, la Terre étant en chute libre).

Le référentiel terrestre $R_T^{*}$ est galiléen si, de plus, la durée de l'étude est très petite devant un jour et les vitesses relatives petites, de sorte que les forces d'inertie de Coriolis et d'entraînement (centrifuge) soient négligeables.

### Q7
#### Solution
La Lune présentant toujours la même face à la Terre, sa période de rotation propre autour de son axe est égale à sa période de révolution autour de la Terre (rotation **synchrone**) : $\Omega_L = \omega_{\text{orbite}}$.

L décrivant un cercle à vitesse uniforme autour de T, sa vitesse angulaire orbitale est donc $\Omega_L = 2{,}66\times10^{-6}$ rad·s⁻¹ (donnée de l'énoncé), d'où la durée d'une révolution :

$$T_{\text{rev}} = \frac{2\pi}{\Omega_L} = \frac{2\pi}{2{,}66\times10^{-6}} \approx 2{,}36\times10^{6}\ \text{s}$$

$$\boxed{T_{\text{rev}} \approx 27\ \text{jours}}$$

Ordre de grandeur : **quelques dizaines de jours (environ un mois)**.

### Q8
#### Solution
L'égalité est le **principe fondamental de la dynamique (théorème de la résultante cinétique) écrit dans le référentiel géocentrique $R_T$ supposé non galiléen** :

- membre de gauche : masse $\mu$ × accélération de M dans $R_T$ ;
- $\vec{R}_{\text{ext}}$ : résultante des forces non gravitationnelles exercées sur M (contact, tension…) ;
- les trois termes $\mu\vec{G}_{\text{Terre}}$, $\mu\vec{G}_{\text{Lune}}$, $\mu\vec{G}_{\text{autres}}$ : forces de gravitation réelles exercées par la Terre, la Lune et les autres astres ;
- le dernier terme $-\mu\,\frac{\mathrm{d}^{2}\overrightarrow{OT}}{\mathrm{d}t^{2}}\big|_{R_O}$ : **force d'inertie d'entraînement** (pas de force de Coriolis : $R_T$ est en translation par rapport à $R_O$).

$R_T$ n'est donc **pas supposé galiléen** dans cette écriture générale (le terme d'entraînement est présent) ; il sera considéré comme galiléen dans la suite de la partie I.2, ce qui revient à supprimer ce terme.

### Q9
#### Solution
Le théorème de la résultante cinétique appliqué à la Terre (masse $m_T$, centre T) dans le référentiel de Copernic $R_O$ galiléen s'écrit :

$$\frac{\mathrm{d}\vec{p}_T}{\mathrm{d}t} = m_T\frac{\mathrm{d}^{2}\overrightarrow{OT}}{\mathrm{d}t^{2}} = \vec{F}_{\text{ext}\to\text{Terre}}$$

Les forces extérieures sont les attractions de la Lune et des autres astres (Soleil compris, non encore négligé à ce stade). La Terre étant à symétrie sphérique, chacune vaut ce que subirait la masse $m_T$ placée en T :

$$\boxed{m_T\left(\frac{\mathrm{d}^{2}\overrightarrow{OT}}{\mathrm{d}t^{2}}\right)_{R_O} = m_T\,\vec{G}_{\text{Lune}}(T) + m_T\,\vec{G}_{\text{autres}}(T)}$$

Reporté dans l'égalité de Q8, ce résultat ne laisse que les termes différentiels (de marée) $\mu[\vec{G}(M) - \vec{G}(T)]$ pour la Lune et les autres astres. Pour le système Terre-Lune isolé de la suite, le second membre se réduit à $\frac{\mathcal{G}\,m_T m_L}{d^{2}}\,\vec{u}$ avec $\vec{u} = \overrightarrow{TL}/d$.

### Q10
#### Solution
Pour un mouvement circulaire uniforme de rayon $d$, le PFD dans $R_T$ galiléen donne $\frac{\mathcal{G}m_T}{d^{2}} = \frac{V^{2}}{d}$ :

$$\boxed{V = \sqrt{\frac{\mathcal{G} m_T}{d}} = \sqrt{\frac{6{,}67\times10^{-11}\times5{,}98\times10^{24}}{3{,}84\times10^{8}}} \approx 1{,}02\times10^{3}\ \text{m}\cdot\text{s}^{-1}}$$

Compatibilité avec Q7 : la vitesse angulaire orbitale $V/d \approx 2{,}65\times10^{-6}$ rad·s⁻¹ est égale à $\Omega_L$ à moins de 1 % près (période $2\pi d/V \approx 27{,}4$ jours, pour 27,3 jours en Q7). **Oui, c'est compatible.**

Le moment cinétique de L par rapport à T (mouvement orbital, $\vec{V}_L \perp \overrightarrow{TL}$) :

$$\boxed{\sigma_L(T) = m_L\,d\,V = m_L\sqrt{\mathcal{G} m_T d} \approx 7{,}34\times10^{22}\times3{,}91\times10^{11} \approx 2{,}87\times10^{34}\ \text{kg}\cdot\text{m}^{2}\cdot\text{s}^{-1}}$$

### Q11
#### Solution
Le couple s'écrit $\vec{\Gamma}(T) = -a\sin(2\theta)\,\delta m\,\frac{\mathcal{G} m_L}{d^{3}}R_T^{2}\,\vec{e_z}$. Par analyse dimensionnelle, avec $[\Gamma] = M L^{2} T^{-2}$ (force × longueur), $[\mathcal{G}] = L^{3}M^{-1}T^{-2}$ et $\sin(2\theta)$ sans dimension :

$$\left[\delta m\,\frac{\mathcal{G} m_L}{d^{3}}R_T^{2}\right] = M\times L^{3}M^{-1}T^{-2}\times M\times L^{-3}\times L^{2} = M L^{2}T^{-2}$$

Ce facteur a déjà la dimension d'un couple :

$$\boxed{a\ \text{est sans dimension}}$$

La constante $K$ s'exprime donc en N·m.

### Q12
#### Solution
Méthode : **théorème du moment cinétique** appliqué à la Terre (solide en rotation autour de l'axe fixe $(T,\vec{e_z})$) dans le référentiel géocentrique $R_T$ supposé galiléen (la Terre y tourne à la vitesse angulaire $\Omega_T$), projeté sur $\vec{e_z}$ :

$$J\frac{\mathrm{d}\Omega_T}{\mathrm{d}t} = \Gamma_z = -K\sin(2\theta)$$

Pour $\theta = 45^{\circ}$, $\sin(2\theta) = 1$, donc avec $J = \frac{2}{5}m_T R_T^{2} \approx 9{,}7\times10^{37}\ \text{kg}\cdot\text{m}^{2}$ :

$$\boxed{\frac{\mathrm{d}\Omega_T}{\mathrm{d}t} = -\frac{K}{J} = -\frac{4{,}3\times10^{16}}{9{,}7\times10^{37}} \approx -4{,}4\times10^{-22}\ \text{rad}\cdot\text{s}^{-2}}$$

$$\boxed{\frac{1}{\Omega_T}\frac{\mathrm{d}\Omega_T}{\mathrm{d}t} = -\frac{K}{J\,\Omega_T} \approx -6{,}1\times10^{-18}\ \text{s}^{-1}}$$

**Commentaire** : la vitesse de rotation de la Terre décroît extrêmement lentement. Sur un an ($3{,}16\times10^{7}$ s), $\delta\Omega_T \approx -1{,}4\times10^{-14}$ rad/s, soit une variation relative $\delta\Omega_T/\Omega_T \approx -1{,}9\times10^{-10}$ par an ; le jour s'allonge d'environ $16\ \mu$s par an, effet cumulatif mais négligeable à l'échelle d'une vie.

### Q13
#### Solution
La conservation du moment cinétique du système isolé Terre-Lune s'écrit $J\Omega_T + \sigma_L(T) = \text{constante}$. Avec $\sigma_L(T) = m_L\sqrt{\mathcal{G}m_T d} \propto \sqrt{d}$ :

$$\delta\sigma_L = \frac{\sigma_L}{2}\,\frac{\delta d}{d}$$

$$J\,\delta\Omega_T + \frac{\sigma_L}{2}\,\frac{\delta d}{d} = 0$$

$$\boxed{\frac{\delta d}{d} = -\frac{2J\,\delta\Omega_T}{\sigma_L}}$$

Sur une période d'un an, avec $\delta\Omega_T \approx -1{,}4\times10^{-14}$ rad/s et $\sigma_L \approx 2{,}87\times10^{34}$ kg·m²/s :

$$\frac{\delta d}{d} \approx \frac{2\times9{,}7\times10^{37}\times1{,}4\times10^{-14}}{2{,}87\times10^{34}} \approx 9{,}4\times10^{-11}$$

$$\boxed{\delta d \approx 9{,}4\times10^{-11}\times3{,}84\times10^{8}\ \text{m} \approx 3{,}6\ \text{cm}\ \text{par an}}$$

La distance Terre-Lune augmente d'environ **quelques centimètres par an**.

**I.3 — Distance Terre-Lune (télémétrie laser)**

### Q14
#### Solution
Un coin de miroirs est constitué de trois miroirs plans orthogonaux deux à deux. Une réflexion sur un miroir de normale $\vec{n}$ transforme la composante du vecteur d'onde selon $\vec{n}$ en son opposé, sans toucher aux deux autres composantes. Après trois réflexions sur trois normales orthogonales, les trois composantes de $\vec{k}$ ont changé de signe :

$$\vec{k}_{\text{sortie}} = -\vec{k}_{\text{entrée}}$$

Le photon émerge donc **exactement en sens inverse de la direction incidente**, quelle que soit l'incidence (dans la limite de l'ouverture du coin), avec un simple décalage latéral. C'est pourquoi l'écho revient vers la Terre.

### Q15
#### Solution
Durée de l'aller-retour :

$$t = \frac{2d}{c} = \frac{2\times3{,}84\times10^{8}}{3{,}00\times10^{8}} \approx 2{,}56\ \text{s}$$

$$\boxed{t \approx 2{,}6\ \text{s}}$$

Dans l'atmosphère d'indice $n > 1$, la vitesse de la lumière vaut $v = c/n < c$ : le trajet réel dure plus longtemps que $2d/c$. En calculant la distance par $c\,t/2$, on **surestime** donc la distance Terre-Lune.

### Q16
#### Solution
Équation d'état du gaz parfait : $PV = nRT$ avec $n = m/\mathcal{M}$ et $\rho = m/V$, donc $P = \frac{\rho}{\mathcal{M}}RT$ :

$$\boxed{\rho(z) = \frac{\mathcal{M}\,P(z)}{R\,T}}$$

### Q17
#### Solution
En équilibre isotherme, la résultante des forces sur une tranche d'atmosphère d'épaisseur $\mathrm{d}z$ donne la loi de la statique des fluides $\frac{\mathrm{d}P}{\mathrm{d}z} = -\rho g = -\frac{\mathcal{M}g}{RT}P$, d'où $P(z) = P_0\exp(-z/H)$ avec l'échelle de hauteur :

$$\boxed{H = \frac{RT}{g\mathcal{M}} = \frac{8{,}31\times288}{9{,}81\times0{,}029} \approx 8{,}4\times10^{3}\ \text{m} \approx 8{,}4\ \text{km}}$$

$$\boxed{\rho(z) = \rho_0\,e^{-z/H}, \qquad \rho_0 = \frac{\mathcal{M}P_0}{RT} \approx 1{,}2\ \text{kg}\cdot\text{m}^{-3}}$$

Par la loi de Gladstone, $(n-1)/\rho$ est constant, donc :

$$\boxed{n(z) - 1 = (n_0 - 1)\,e^{-z/H} = 3{,}1\times10^{-4}\,e^{-z/H}}$$

### Q18
#### Solution
Le temps de trajet aller simple s'écrit $\int_0^{h}\frac{n(z)}{c}\mathrm{d}z + \frac{d-h}{c}$ ; sur l'aller-retour :

$$t = \frac{2}{c}\left[d - h + \int_0^{h} n(z)\,\mathrm{d}z\right] = \frac{2}{c}\left[d + (n_0-1)\int_0^{h} e^{-z/H}\mathrm{d}z\right]$$

Comme $H \ll h$, $\int_0^{h} e^{-z/H}\mathrm{d}z = H(1 - e^{-h/H}) \approx H$, donc $c\,t/2 \approx d + (n_0-1)H$. L'évaluation erronée $c\,t/2$ surestime la distance de :

$$\boxed{\delta d = (n_0 - 1)\,H = 3{,}1\times10^{-4}\times8{,}4\times10^{3} \approx 2{,}6\ \text{m}}$$

Sur l'aller-retour, l'écart entre $c\,t$ et $2d$ est le double : $2(n_0-1)H \approx 5{,}2$ m.

### Q19
#### Solution
Dans ce plasma localement neutre ($\rho_{\text{charge}} = 0$, ions immobiles, courant porté par les électrons) :

$$\vec{\nabla}\cdot\vec{E} = 0$$

$$\vec{\nabla}\cdot\vec{B} = 0$$

$$\vec{\nabla}\wedge\vec{E} = -\frac{\partial\vec{B}}{\partial t}$$

$$\vec{\nabla}\wedge\vec{B} = \mu_0\vec{j} + \mu_0\varepsilon_0\frac{\partial\vec{E}}{\partial t}$$

La structure de l'onde est une **onde plane** ; de plus $\vec{\nabla}\cdot\vec{E} = 0$ impose $\vec{k}\cdot\vec{E} = 0$ : l'onde est **transverse** ($\vec{E} \perp \vec{e_z}$). L'équation de Maxwell-Faraday donne $\vec{B} = \frac{k}{\omega}\,\vec{e_z}\wedge\vec{E}$ : $\vec{B}$ est aussi transverse, orthogonal à $\vec{E}$, et $(\vec{e_z}, \vec{E}, \vec{B})$ est un trièdre direct.

### Q20
#### Solution
Bilan des forces sur un électron du plasma (référentiel galiléen) : force de Lorentz $\vec{F} = -e(\vec{E} + \vec{v}\wedge\vec{B})$ et poids $m\vec{g}$. Le poids est négligeable devant la force électrique ; les collisions sont négligeables (plasma peu dense). Enfin $\lVert\vec{v}\wedge\vec{B}\rVert \sim \frac{v}{c}E \ll E$ (car $B \sim E/c$ et $v \ll c$) : on retient uniquement $\vec{F} \approx -e\vec{E}$.

### Q21
#### Solution
PFD sur un électron : $m\frac{\mathrm{d}\vec{v}}{\mathrm{d}t} = -e\vec{E}$. En régime sinusoïdal forcé de pulsation $\omega$, en notation complexe ($\frac{\mathrm{d}}{\mathrm{d}t} \to i\omega$) :

$$i\omega m\vec{V} = -e\vec{E}$$

$$\boxed{\vec{V} = \frac{i e}{m\omega}\,\vec{E}}$$

La densité volumique de courant est $\vec{j} = -N e\vec{V}$ :

$$\boxed{\vec{j} = \alpha\vec{E}, \qquad \alpha = -\frac{i N e^{2}}{m\omega}}$$

La conductivité complexe $\alpha$ est imaginaire pure, de partie imaginaire négative.

### Q22
#### Solution
En combinant les équations de Maxwell : $\vec{\nabla}\wedge(\vec{\nabla}\wedge\vec{E}) = -\frac{\partial}{\partial t}(\vec{\nabla}\wedge\vec{B}) = -\mu_0\frac{\partial\vec{j}}{\partial t} - \frac{1}{c^{2}}\frac{\partial^{2}\vec{E}}{\partial t^{2}}$. Avec $\vec{\nabla}\wedge(\vec{\nabla}\wedge\vec{A}) = \vec{\nabla}(\vec{\nabla}\cdot\vec{A}) - \Delta\vec{A}$ et $\vec{\nabla}\cdot\vec{E} = 0$ :

$$\boxed{\Delta\vec{E} - \frac{1}{c^{2}}\frac{\partial^{2}\vec{E}}{\partial t^{2}} = \mu_0\frac{\partial\vec{j}}{\partial t}}$$

### Q23
#### Solution
Avec $\vec{j} = \alpha\vec{E}$ et l'onde plane $\vec{E} = \vec{E_0}e^{i(\omega t - kz)}$ ($\Delta \to -k^{2}$, $\partial_t \to i\omega$) :

$$-k^{2}\vec{E} + \frac{\omega^{2}}{c^{2}}\vec{E} = i\omega\mu_0\alpha\vec{E}$$

$$k^{2} = \frac{\omega^{2}}{c^{2}} - i\omega\mu_0\alpha$$

Avec $\alpha = -\frac{iNe^{2}}{m\omega}$ et en posant $\omega_p^{2} = \frac{Ne^{2}}{m\varepsilon_0}$ (pulsation plasma, puisque $i\omega\mu_0\alpha = \frac{\mu_0 Ne^{2}}{m} = \frac{\omega_p^{2}}{c^{2}}$) :

$$\boxed{k^{2} = \frac{\omega^{2} - \omega_p^{2}}{c^{2}}, \qquad \omega_p = \sqrt{\frac{Ne^{2}}{m\varepsilon_0}}}$$

### Q24
#### Solution
Si $\omega < \omega_p$, $k^{2} < 0$ : $k$ est imaginaire pur, l'onde est évanescente, **la propagation est impossible**. L'ionosphère se comporte comme un **filtre passe-haut** en fréquence (fréquences coupées sous $f_p = \omega_p/2\pi$).

Avec $N = 1{,}0\times10^{12}\ \text{m}^{-3}$ :

$$\omega_p = \sqrt{\frac{10^{12}\times(1{,}6\times10^{-19})^{2}}{9{,}1\times10^{-31}\times8{,}85\times10^{-12}}} \approx 5{,}6\times10^{7}\ \text{rad}\cdot\text{s}^{-1}$$

$$\lambda_p = \frac{2\pi c}{\omega_p} \approx 33\ \text{m}$$

Condition de propagation (longueur d'onde dans le vide) :

$$\boxed{\lambda < \lambda_p \approx 33\ \text{m} \quad (f > f_p \approx 9\ \text{MHz})}$$

### Q25
#### Solution
De la relation de dispersion, avec $\lambda_p = 2\pi c/\omega_p$ et $\lambda = 2\pi c/\omega$ :

$$v_\phi = \frac{\omega}{k} = \frac{c}{\sqrt{1 - (\omega_p/\omega)^{2}}} = \boxed{\frac{c}{\sqrt{1 - (\lambda/\lambda_p)^{2}}}}$$

$$v_g = \frac{\mathrm{d}\omega}{\mathrm{d}k} = c\sqrt{1 - (\omega_p/\omega)^{2}} = \boxed{c\sqrt{1 - (\lambda/\lambda_p)^{2}}}$$

Pour le laser de télémétrie $\lambda = 0{,}532\ \mu$m $= 532$ nm (l'énoncé imprime « 0,532 nm », lu 0,532 µm ; avec la valeur imprimée, $\lambda/\lambda_p \approx 1{,}6\times10^{-11}$ et la conclusion est la même), $\lambda/\lambda_p \approx 1{,}6\times10^{-8}$, donc :

$$\boxed{v_\phi \approx v_g \approx c = 3{,}00\times10^{8}\ \text{m}\cdot\text{s}^{-1}}$$

C'est la **vitesse de groupe** qui intervient dans la mesure de distance (transport de l'énergie et du signal). La correction relative est de l'ordre de $\frac{1}{2}(\lambda/\lambda_p)^{2} \sim 10^{-16}$ : **aucune correction n'est nécessaire** dans l'évaluation de $d$.

## Partie II — On part vers la Lune (propulsion)

### Q26
#### Solution
- **Unidirectionnel** : à chaque instant, en une section droite donnée, toutes les grandeurs (pression, vitesse, température, masse volumique) sont uniformes et la vitesse est dirigée selon $\vec{e_x}$ ; l'écoulement ne dépend que de la coordonnée $x$ : $c(x)$, $P(x)$…
- **Stationnaire** : aucune grandeur ne dépend du temps ($\partial/\partial t = 0$) ; le champ de vitesse en un point fixé est constant au cours du temps.
- **Isentropique** : chaque particule de fluide évolue de façon adiabatique et réversible, son entropie massique reste constante le long de sa trajectoire ($s = \text{constante}$).

L'hypothèse isentropique est justifiée car l'écoulement dans la tuyère est très rapide (pas d'échange de chaleur avec l'extérieur : adiabatique) et peu dissipatif (pas de choc, frottements négligés : réversible).

### Q27
#### Solution
Loi de Laplace pour une évolution isentropique (adiabatique réversible) d'un gaz parfait :

$$P V^{\gamma} = \text{constante}$$

Avec $PV = nRT$, on en déduit la relation entre température et pression :

$$\boxed{T\,P^{\frac{1-\gamma}{\gamma}} = \text{constante}}$$

### Q28
#### Solution
Pour un gaz parfait, $\mathrm{d}H = C_P\,\mathrm{d}T$. Avec $C_P - C_V = nR$ et $\gamma = C_P/C_V$ (capacités de la quantité $n$, comme dans l'énoncé), $C_P = \frac{\gamma\,nR}{\gamma-1}$, supposée constante :

$$\boxed{H = C_P\,T = \frac{n\gamma R}{\gamma-1}\,T \quad \text{(à une constante additive près)}}$$

### Q29
#### Solution
Entre $t$ et $t + \mathrm{d}t$, le système fermé suivi passe de PQRS à P'Q'R'S'. Il reçoit à l'entrée le volume $v_e D_m\,\mathrm{d}t$ sous la pression $P_e$, et fournit à la sortie le volume $v_s D_m\,\mathrm{d}t$ sous la pression $P_s$. Le travail des forces de pression **reçu** par le système est donc :

$$\boxed{\delta W = D_m\,\mathrm{d}t\,(P_e v_e - P_s v_s)}$$

### Q30
#### Solution
Premier principe appliqué au système fermé, adiabatique ($\delta Q = 0$) : variation d'énergie (interne + cinétique) égale au travail reçu. En régime stationnaire, la partie commune P'Q'RS garde la même énergie entre $t$ et $t+\mathrm{d}t$ : la variation se réduit à l'énergie de la masse $D_m\mathrm{d}t$ sortie (RSS'R') moins celle de la masse $D_m\mathrm{d}t$ entrée (PQQ'P'), égale au travail de Q29 :

$$D_m\,\mathrm{d}t\left[\left(u_s + \frac{c_s^{2}}{2}\right) - \left(u_e + \frac{c_e^{2}}{2}\right)\right] = D_m\,\mathrm{d}t\,(P_e v_e - P_s v_s)$$

Avec l'enthalpie massique $h = u + Pv$ :

$$\boxed{h_e + \frac{c_e^{2}}{2} = h_s + \frac{c_s^{2}}{2}}$$

La conservation du débit massique s'écrit, avec $v(x) = 1/\rho(x)$ volume massique :

$$\boxed{D_m = \rho(x)\,c(x)\,A(x) = \frac{A(x)\,c(x)}{v(x)}}$$

### Q31
#### Solution
En négligeant $c_e^{2}/2$ devant les autres termes, Q30 donne $c_s^{2}/2 = h_e - h_s = c_p(T_e - T_s)$ (enthalpie massique d'un gaz parfait, $c_p = \frac{\gamma R}{\mathcal{M}(\gamma-1)}$). Avec la loi de Laplace $T_s = T_e\,(P_s/P_e)^{(\gamma-1)/\gamma}$ et $C^{2} = \frac{\gamma R T_e}{\mathcal{M}}$ (vitesse du son en entrée) :

$$\boxed{\frac{c_s^{2}}{2} = \frac{C^{2}}{\gamma-1}\left[1 - \left(\frac{P_s}{P_e}\right)^{\frac{\gamma-1}{\gamma}}\right]}$$

soit :

$$\left(\frac{c_s}{C}\right)^{2} = \frac{2}{\gamma-1}\left[1 - \left(\frac{P_s}{P_e}\right)^{\frac{\gamma-1}{\gamma}}\right]$$

Application numérique ($P_e = 80$ bar, $P_s = 1$ bar, $\gamma = 1{,}4$, $\frac{\gamma-1}{\gamma} = 0{,}286$) :

$$\left(\frac{1}{80}\right)^{0{,}286} = e^{0{,}286\ln(1/80)} \approx 0{,}286$$

$$\boxed{\frac{c_s}{C} = \sqrt{\frac{2}{0{,}4}\left(1 - 0{,}286\right)} = \sqrt{5\times0{,}714} \approx 1{,}9}$$

L'écoulement en sortie est **supersonique** ($c_s \approx 1{,}9\,C$).

## Partie III — On vit sur la Lune

**III.1 — Composition chimique du sol lunaire**

### Q32
#### Solution
- Silicium ($Z = 14$) : $1s^{2}2s^{2}2p^{6}3s^{2}3p^{2}$ ; couche de valence $3s^{2}3p^{2}$ (4 électrons de valence).
- Oxygène ($Z = 8$) : $1s^{2}2s^{2}2p^{4}$ ; couche de valence $2s^{2}2p^{4}$ (6 électrons de valence).

La **valence principale du silicium est 4** (tétravalence). Autre élément de la même colonne (colonne 14) : le **carbone** C (ou Ge, Sn, Pb).

### Q33
#### Solution
Notons $x$ et $y$ les abondances de $^{29}$Si et $^{30}$Si, avec $x + y = 1 - 0{,}9323 = 0{,}0677$. La masse molaire moyenne s'écrit :

$$28{,}1 = 0{,}9323\times28 + 29x + 30y$$

Comme $y = 0{,}0677 - x$, il vient $28{,}1 = 28{,}1354 - x$, donc :

$$\boxed{x \approx 3{,}5\times10^{-2}\ (3{,}54\ \%) \qquad y \approx 3{,}2\times10^{-2}\ (3{,}23\ \%)}$$

Masse molaire de la silice : $\boxed{M(\mathrm{SiO_2}) = 28{,}1 + 2\times16{,}0 = 60{,}1\ \text{g}\cdot\text{mol}^{-1}}$.

### Q34
#### Solution
Structure de type diamant : les atomes de Si occupent les **sites cfc** (8 sommets à 1/8 + 6 centres de faces à 1/2, soit 4 atomes) et **un site tétraédrique sur deux** (8 sites tétraédriques, moitié occupés, soit 4 atomes) :

$$\boxed{\text{8 atomes de Si par maille} \qquad \text{coordinence} = 4}$$

Schéma : cube d'arête $a$ avec un atome à chaque sommet et au centre de chaque face, plus quatre atomes aux centres de quatre des huit petits cubes d'arête $a/2$, pris en alternance : $(\frac14,\frac14,\frac14)$, $(\frac34,\frac34,\frac14)$, $(\frac34,\frac14,\frac34)$, $(\frac14,\frac34,\frac34)$ en unités de $a$. Chaque atome a quatre plus proches voisins, à la distance $a\sqrt{3}/4$, aux sommets d'un tétraèdre.

La masse d'une maille est $8M/N_A$, donc $a^{3} = \frac{8M}{N_A\rho}$ :

$$a = \left(\frac{8\times28{,}1\times10^{-3}}{6{,}02\times10^{23}\times2\,330}\right)^{1/3} \approx 5{,}43\times10^{-10}\ \text{m}$$

$$\boxed{a \approx 0{,}543\ \text{nm} = 543\ \text{pm}}$$

**III.2 — Production de dioxygène à partir du sol**

### Q35
#### Solution
Réaction (1) : $\mathrm{SiO_2 = Si + O_2}$ (gaz). Par définition, $\Delta_r H^{\circ}(1) = \Delta_f H^{\circ}(\mathrm{Si}) + \Delta_f H^{\circ}(\mathrm{O_2}) - \Delta_f H^{\circ}(\mathrm{SiO_2})$.

Pour $T < 1683$ K (Si et $\mathrm{SiO_2}$ solides) :

$$\boxed{\Delta_r H^{\circ}(1) = 0 + 0 - (-910) = +910\ \text{kJ}\cdot\text{mol}^{-1}}$$

Pour $1683 < T < 1883$ K (Si liquide, $\Delta_f H^{\circ}(\mathrm{Si,l}) = \Delta_{\text{fus}}H(\mathrm{Si}) = +46$ kJ/mol) :

$$\boxed{\Delta_r H^{\circ}(1) = 46 + 0 + 910 = +956\ \text{kJ}\cdot\text{mol}^{-1}}$$

**Commentaire** : $\Delta_r H^{\circ} > 0$, la réaction est fortement **endothermique** dans les deux domaines.

### Q36
#### Solution
$\Delta_r S^{\circ}(1) = S^{\circ}(\mathrm{Si}) + S^{\circ}(\mathrm{O_2}) - S^{\circ}(\mathrm{SiO_2})$.

Pour $T < 1683$ K :

$$\boxed{\Delta_r S^{\circ}(1) = 19 + 205 - 40 = +184\ \text{J}\cdot\text{K}^{-1}\cdot\text{mol}^{-1}}$$

Pour $1683 < T < 1883$ K, $S^{\circ}(\mathrm{Si,l}) = S^{\circ}(\mathrm{Si,s}) + \frac{\Delta_{\text{fus}}H}{T_{\text{fus}}} = 19 + \frac{46\,000}{1683} \approx 46{,}3$ J·K⁻¹·mol⁻¹ :

$$\boxed{\Delta_r S^{\circ}(1) = 46{,}3 + 205 - 40 \approx +211\ \text{J}\cdot\text{K}^{-1}\cdot\text{mol}^{-1}}$$

**Commentaire** : $\Delta_r S^{\circ} > 0$ (une mole de gaz est formée à partir de phases condensées) : le désordre augmente.

### Q37
#### Solution
Pour $1683 < T < 1883$ K, en supposant $\Delta_r H^{\circ}$ et $\Delta_r S^{\circ}$ indépendants de $T$ (données du tableau) :

$$\boxed{\Delta_r G^{\circ}(1)(T) = 956 - 0{,}211\,T \quad (\text{kJ}\cdot\text{mol}^{-1})}$$

À $T = 1880$ K : $\Delta_r G^{\circ} = 956 - 0{,}2113\times1880 \approx 558{,}7\ \text{kJ}\cdot\text{mol}^{-1}$, d'où $\ln K^{0} = -\frac{\Delta_r G^{\circ}}{RT}$ :

$$\ln K^{0} = -\frac{558\,700}{8{,}31\times1880} \approx -35{,}7$$

$$\boxed{K^{0}(1880\ \text{K}) = e^{-35{,}7} \approx 3\times10^{-16}}$$

Les solides purs ont une activité égale à 1, donc $K^{0} = P_{\mathrm{O_2}}/P^{0}$. À l'équilibre :

$$\boxed{P_{\mathrm{O_2}} = K^{0}P^{0} \approx 3\times10^{-16}\ \text{bar}}$$

pression totalement négligeable.

### Q38
#### Solution
La respiration humaine exige une pression partielle de dioxygène de l'ordre de celle de l'air, soit $P_{\mathrm{O_2}} \approx 0{,}21$ bar, donc :

$$\boxed{k = \frac{P_{\mathrm{O_2}}}{P^{0}} \approx 0{,}21}$$

Dans le domaine $1883 < T < 2503$ K, $\Delta_r G^{\circ} = 948 - 0{,}205\,T$ kJ/mol reste positif (au moins $948 - 0{,}205\times2503 \approx 435$ kJ/mol en $T = 2503$ K), donc $\ln K^{0} = -\frac{\Delta_r G^{\circ}}{RT} \leq -20{,}9$, soit $K^{0} \leq 8\times10^{-10} \ll 0{,}21$.

**Conclusion : non, ce n'est pas possible dans ce domaine de température.**

### Q39
#### Solution
Il faut $\Delta_r G^{\circ}(T) = -RT\ln k$, avec $\ln 0{,}21 \approx -1{,}56$, soit $\Delta_r G^{\circ} \approx +0{,}0130\,T$ (kJ/mol).

- Domaine $2503 < T < 2628$ K : $940 - 0{,}202\,T = 0{,}0130\,T$ donne $T \approx 4370$ K, **hors du domaine**.
- Domaine $T > 2628$ K : $1237 - 0{,}315\,T = 0{,}0130\,T$ donne :

$$\boxed{T = \frac{1237}{0{,}328} \approx 3{,}8\times10^{3}\ \text{K} \approx 3770\ \text{K}}$$

À cette température (supérieure aux températures d'ébullition de $\mathrm{SiO_2}$, 2503 K, et de Si, 2628 K) : **tous les composés sont à l'état gazeux** ($\mathrm{SiO_2}$ gaz, Si gaz, $\mathrm{O_2}$ gaz).

**Conclusion** : obtenir du dioxygène respirable par la réaction (1) exigerait de porter le milieu à environ 3800 K, où la silice et le silicium sont eux-mêmes vaporisés : la méthode envisagée **n'est pas pertinente**.

### Q40
#### Solution
Neutralité électrique de $\mathrm{Ca_xAl_y(SiO_4)_n}$ : $2x + 3y = 4n$.

- Pour $n = 2$ : $2x + 3y = 8$, solution entière minimale : $\boxed{x = 1,\ y = 2}$ ($\mathrm{CaAl_2(SiO_4)_2}$).
- Pour $n = 3$ : $2x + 3y = 12$, solution entière minimale : $\boxed{x = 3,\ y = 2}$ ($\mathrm{Ca_3Al_2(SiO_4)_3}$).

Bilan de l'altération de l'anorthite $\mathrm{CaAl_2Si_2O_8}$ ($x=1$, $y=2$) par l'eau et le dioxyde de carbone. En ajustant : $\mathrm{CaAl_2Si_2O_8} + a\,\mathrm{CO_2} + b\,\mathrm{H_2O} \to c\,\mathrm{CaCO_3} + d\,\mathrm{Al_2Si_2O_5(OH)_4}$. Ca : $c = 1$ ; Al : $d = 1$ ; Si : $2 = 2d$ OK ; C : $a = 1$ ; H : $2b = 4$ donc $b = 2$ ; O : $8 + 2 + 2 = 12 = 3 + 9$ OK. D'où :

$$\boxed{\mathrm{CaAl_2Si_2O_8 + CO_2 + 2\,H_2O \to CaCO_3 + Al_2Si_2O_5(OH)_4}}$$

**III.3 — Sources d'eau et production de dioxygène par électrolyse**

### Q41
#### Solution
Quantité de matière de dioxygène respirée par minute et par personne ($P = 1$ bar $= 10^{5}$ Pa, $V = 1{,}6$ L $= 1{,}6\times10^{-3}$ m³, $T = 293$ K) :

$$q = \frac{PV}{RT} = \frac{10^{5}\times1{,}6\times10^{-3}}{8{,}31\times293} \approx 6{,}6\times10^{-2}\ \text{mol}\cdot\text{min}^{-1}$$

Durée totale : $182\times24\times60 = 2{,}6208\times10^{5}$ min pour chaque habitant. Dioxygène total pour 4 habitants :

$$n_{\mathrm{O_2}} = 4\times6{,}57\times10^{-2}\times2{,}6208\times10^{5} \approx 6{,}89\times10^{4}\ \text{mol}$$

Électrolyse : $2\mathrm{H_2O} \to 2\mathrm{H_2} + \mathrm{O_2}$, donc $n_{\mathrm{H_2O}} = 2n_{\mathrm{O_2}} \approx 1{,}38\times10^{5}$ mol :

$$\boxed{m_{\mathrm{H_2O}} \approx 1{,}38\times10^{5}\times18\ \text{g} \approx 2{,}5\times10^{3}\ \text{kg} \approx 2{,}5\ \text{tonnes d'eau}}$$

Hydrogène produit simultanément : $n_{\mathrm{H_2}} = 2\,n_{\mathrm{O_2}} \approx 1{,}38\times10^{5}$ mol :

$$\boxed{m_{\mathrm{H_2}} \approx 1{,}38\times10^{5}\times2\ \text{g} \approx 276\ \text{kg} \quad (V \approx 3{,}4\times10^{3}\ \text{m}^{3}\ \text{à 1 bar, 20 °C})}$$

### Q42
#### Solution
a) À la **cathode** (réduction) : $2\mathrm{H}^{+} + 2e^{-} \to \mathrm{H_2}$ en milieu acide (couple $\mathrm{H_2O/H_2}$, $E^{0} = 0{,}00$ V). À l'**anode** (oxydation) : $2\mathrm{H_2O} \to \mathrm{O_2} + 4\mathrm{H}^{+} + 4e^{-}$ (couple $\mathrm{O_2/H_2O}$, $E^{0} = 1{,}23$ V). Bilan : $2\mathrm{H_2O} \to 2\mathrm{H_2} + \mathrm{O_2}$. Du point de vue énergétique, il faut minimiser les surtensions : **platine à l'anode** (0,5 V plutôt que 1,6 V sur graphite) et **platine à la cathode** ($-0{,}07$ V plutôt que $-0{,}4$ V sur fer). Choix optimal : **électrodes de platine aux deux électrodes**.

b) Allure des courbes intensité-potentiel : à la cathode, le courant de réduction devient significatif pour $E \lesssim E_{\text{éq}} - \lvert\eta_c\rvert$ (soit $E \lesssim -0{,}07$ V sur platine) ; à l'anode, le courant d'oxydation démarre pour $E \gtrsim E_{\text{éq}} + \eta_a$ (soit $E \gtrsim 1{,}73$ V sur platine). Entre les deux, seul un courant résiduel circule. La tension de cellule minimale est $U_{\min} = 1{,}23 + \eta_a + \lvert\eta_c\rvert$.

c) Avec électrodes de platine, $U_{\min} = 1{,}23 + 0{,}5 + 0{,}07 = 1{,}80$ V. La tension imposée $U = 3{,}8$ V sert d'abord à vaincre $U_{\min}$, le reste aux pertes ohmiques $RI$ :

$$\boxed{I = \frac{U - U_{\min}}{R} = \frac{3{,}8 - 1{,}8}{50} = 0{,}040\ \text{A} = 40\ \text{mA}}$$

Quatre électrons par molécule de $\mathrm{O_2}$ : quantité produite par minute (rendement faradique idéal) :

$$\boxed{q_{\mathrm{O_2}} = \frac{I\,\Delta t}{4F} = \frac{0{,}040\times60}{4\times96\,500} \approx 6{,}2\times10^{-6}\ \text{mol}\cdot\text{min}^{-1}}$$

Puissance minimale du générateur :

$$\boxed{P_{\min} = U\,I = 3{,}8\times0{,}040 = 0{,}152\ \text{W}}$$

Énergie fournie pour la respiration des 4 habitants pendant 182 jours : la charge totale nécessaire est $Q = 4F n_{\mathrm{O_2}}$ avec $n_{\mathrm{O_2}} \approx 6{,}89\times10^{4}$ mol, et l'énergie $E = UQ$ (indépendante de $I$) :

$$\boxed{E = 3{,}8\times4\times96\,500\times6{,}89\times10^{4} \approx 1{,}0\times10^{11}\ \text{J} \approx 2{,}8\times10^{4}\ \text{kWh}}$$

**III.4 — Composition physique du sol lunaire (informatique et bases de données)**

### Q43
#### Solution
- Table `Tobservatoire` : la clé primaire naturelle est **`id`** (identifiant unique de chaque site).
- Table `Tintensite` : aucune colonne seule n'est unique (`idobservatoire` se répète), mais le triplet (**`idobservatoire`, `date`, `heure`**) identifie chaque mesure : c'est une clé primaire composite possible.

Nombre de lignes : `Tobservatoire` contient **258 lignes** (258 sites). `Tintensite` : 258 sites × 2 dates × 144 mesures par jour (de 0:00 à 23:50 par pas de 10 min) :

$$\boxed{\text{Tintensite} : 258\times2\times144 = 74\,304\ \text{lignes}}$$

### Q44
#### Solution
Latitude et longitude du Mont Wilson :

```sql
SELECT latitude, longitude
FROM Tobservatoire
WHERE nom = 'Mont Wilson';
```

Intensité observée le 27 octobre 1939 à 9 h 20 au Mont Wilson :

```sql
SELECT Tintensite.intensite
FROM Tintensite
JOIN Tobservatoire ON Tintensite.idobservatoire = Tobservatoire.id
WHERE Tobservatoire.nom = 'Mont Wilson'
  AND Tintensite.date = '27/10/1939'
  AND Tintensite.heure = '09:20:00';
```

### Q45
#### Solution
Récupération des intensités dans une liste `flux` :

```python
flux = [ligne[2] for ligne in data]
```

Extraits de `flux` de 8 h 00 à 13 h 00 (une mesure toutes les 10 min depuis 0 h 00 : indices 48 à 78) et tracé :

```python
import matplotlib.pyplot as plt

extrait = flux[48:79]
temps = [8 + k / 6 for k in range(len(extrait))]
plt.plot(temps, extrait)
plt.show()
```

Variante qui relit l'heure de chaque ligne de `data` au lieu de compter les indices.

Représentation graphique le 27/10/1939 entre 8 h et 13 h :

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

**III.5 — Déplacements sur la Lune**

### Q46
#### Solution
Vitesse de libération : $v_{\text{lib}} = \sqrt{\frac{2\mathcal{G}M}{R}}$.

$$v_{\text{lib},T} = \sqrt{\frac{2\times6{,}67\times10^{-11}\times5{,}98\times10^{24}}{6{,}37\times10^{6}}} \approx 1{,}12\times10^{4}\ \text{m}\cdot\text{s}^{-1} = 11{,}2\ \text{km/s}$$

$$v_{\text{lib},L} = \sqrt{\frac{2\times6{,}67\times10^{-11}\times7{,}34\times10^{22}}{1{,}75\times10^{6}}} \approx 2{,}4\times10^{3}\ \text{m}\cdot\text{s}^{-1} = 2{,}4\ \text{km/s}$$

La vitesse de libération lunaire est environ **5 fois plus faible** que la terrestre et ne vaut qu'environ 5 fois la vitesse quadratique moyenne des molécules d'un gaz comme $\mathrm{N_2}$ ($\sqrt{3RT/\mathcal{M}} \approx 0{,}5$ km/s vers 300 K), contre plus de 20 fois sur Terre : la queue de la distribution de Maxwell dépasse $v_{\text{lib},L}$, les molécules s'échappent (échappement de Jeans, accentué par le vent solaire) au cours du temps géologique. La Lune ne peut donc retenir d'atmosphère, d'où la nécessité du **scaphandre** (atmosphère artificielle pressurisée et oxygénée).

### Q47
#### Solution
Sur la Lune, $g_L \approx g_T/6$ (Q3c) : le poids est six fois plus faible. Une impulsion musculaire donnée produit alors un saut balistique de hauteur $h = v_0^{2}/(2g_L)$ six fois plus grande et de durée $2v_0/g_L$ six fois plus longue ; marcher (qui suppose un appui au sol avec une réaction normale suffisante et une friction $\mu m g$ six fois moindre) devient inefficace. On se déplace donc plutôt **en bonds** (sauts kangourou), ce que les astronautes d'Apollo ont effectivement adopté.

## Bilan

- **Partie I** : théorème de Gauss (sphère chargée, puis analogie gravitation avec le signe $-4\pi\mathcal{G}$) ; référentiels galiléens et forces d'inertie ; troisième loi de Kepler ($V = \sqrt{\mathcal{G}m_T/d}$, $T_{\text{rev}} \approx 27$ j) ; théorème du moment cinétique pour les marées ($\mathrm{d}\Omega_T/\mathrm{d}t = -K/J \approx -4{,}4\times10^{-22}$ rad/s²) et conservation du moment cinétique Terre-Lune ($\delta d \approx 3{,}6$ cm/an) ; télémétrie laser ($t \approx 2{,}56$ s, surestimation atmosphérique $\approx 2{,}6$ m) ; plasma ionosphérique (relation de dispersion $k^{2} = (\omega^{2}-\omega_p^{2})/c^{2}$, filtre passe-haut, $\lambda_p \approx 33$ m, $v_\phi \approx v_g \approx c$ pour le laser visible).
- **Partie II** : loi de Laplace, enthalpie du gaz parfait, premier principe en système ouvert ($h_e + c_e^{2}/2 = h_s + c_s^{2}/2$), débit massique, vitesse de sortie supersonique $c_s/C = \sqrt{\frac{2}{\gamma-1}[1-(P_s/P_e)^{(\gamma-1)/\gamma}]} \approx 1{,}9$.
- **Partie III** : chimie (structures électroniques, maille diamant du Si : 8 atomes, coordinence 4, $a \approx 0{,}543$ nm ; $\Delta_r H^{\circ} = +910$ puis $+956$ kJ/mol, $\Delta_r S^{\circ} = +184$ puis $+211$ J/K/mol ; $K^{0}(1880\ \text{K}) \approx 3\times10^{-16}$ ; réaction (1) irréaliste, il faudrait $T \approx 3770$ K) ; électrolyse (Pt/Pt, $I = 40$ mA, $P = 0{,}152$ W, $E \approx 1{,}0\times10^{11}$ J pour 4 personnes pendant 6 mois) ; SQL et Python (clés, requêtes, `plot`) ; vitesses de libération (11,2 km/s contre 2,4 km/s) expliquant l'absence d'atmosphère lunaire et le déplacement en bonds.