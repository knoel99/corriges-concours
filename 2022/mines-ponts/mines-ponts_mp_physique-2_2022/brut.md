# Mines-Ponts MP — Physique 2 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Physique II, filière MP, session 2022 du concours commun Mines-Ponts (durée 3 h, calculatrice et tout dispositif électronique interdits ; énoncé de 8 pages + formulaire). Le problème, « À propos des araignées », comporte **trois parties indépendantes et 20 questions** :

- **Partie I — Des araignées volantes** (Q1 à Q8) : électrostatique — modèle « condensateur plan » de l'atmosphère (champ au sol $E_0 = 120$ V/m, ionosphère à $z_0 = 60$ km), éventail de $2n$ fils de soie chargés modélisé par un cône (potentiel, énergie d'interaction, équilibre, petites oscillations), force de lévitation, puis effet de pointe au voisinage d'un coin conducteur (équation de Laplace en coordonnées polaires) ;
- **Partie II — Propriétés mécaniques des fils d'araignée** (Q9 à Q14) : loi de Hooke d'un fil (dimension du module de Young, ressort équivalent), fil tendu chargé en son milieu (loi de puissance $h \propto m^{1/3}$), araignée catapulte *Hyptiote cavatus* (allongement, raideur, puissance musculaire), pendule de Spiderman (tension maximale $3mg$) et nombre minimal de filaments ;
- **Partie III — Produire de la musique avec des fils d'araignée** (Q15 à Q20) : ondes transverses d'un fil tendu (équation de d'Alembert, célérité $c = \sqrt{T/\mu}$), ondes stationnaires, tension pour une note de 300 Hz, puis corde raide (relation de dispersion, fréquences propres $f_n = \frac{nc}{2\ell}\sqrt{1+Bn^2}$, inharmonicité).

**Limite de la source** : l'énoncé a été extrait en texte sans OCR des figures ; la figure 5 (mesures $h(m)$) et la figure 9 du formulaire (graphe de $\ln x$) sont des images sans données textuelles. Les questions qui s'y appuient sont traitées par la méthode, avec la réponse déductible du texte ; la limite est signalée dans la revue.

## Partie I — Des araignées volantes

### Q1
#### Solution
Schématisation sphérique : diamètre $d$ de l'ordre de quelques mm (2 à 7 mm), masse volumique voisine de celle de l'eau $\rho \approx \rho_e = 1{,}0\times10^3$ kg/m³. Prenons $d \approx 4$ mm, soit un rayon $r \approx 2$ mm :

$$m \approx \rho\,\frac{4}{3}\pi r^3$$

$$m \approx 1{,}0\times10^3 \times \frac{4}{3}\pi \times (2\times10^{-3})^3 \approx 3\times10^{-5}\ \text{kg}$$

$$\boxed{mg \approx 3\times10^{-4}\ \text{N},\ \text{soit un ordre de grandeur } mg \sim 10^{-4}\ \text{N}}$$

Sur toute la gamme de tailles annoncée (2–7 mm), $mg$ varie de $\approx 4\times10^{-5}$ N à $\approx 2\times10^{-3}$ N.

### Q2
#### Solution
Par temps clair, le champ au sol vaut $E_0 = 120$ V/m, dirigé vers le centre de la Terre. À la surface d'un conducteur, le théorème de Gauss (pillbox) donne $E = \sigma/\varepsilon_0$, d'où :

$$\sigma = \varepsilon_0 E_0$$

$$\sigma \approx 8{,}9\times10^{-12} \times 120 \approx 1{,}1\times10^{-9}\ \text{C}\cdot\text{m}^{-2}$$

Le champ étant dirigé vers le sol, le sol porte une charge **négative** :

$$\boxed{\sigma \approx -1\ \text{nC}\cdot\text{m}^{-2}}$$

Dans le modèle condensateur plan à champ uniforme, la différence de potentiel prédite est :

$$U_{\text{modèle}} = E_0 z_0 = 120 \times 60\times10^{3} = 7{,}2\times10^{6}\ \text{V} = 7{,}2\ \text{MV}$$

La mesure donne 360 kV, soit un facteur 20 de moins. **Conclusion** : le modèle à champ uniforme sur toute l'épaisseur est quantitativement faux ; en réalité le champ décroît fortement avec l'altitude (charges d'espace dans l'atmosphère), les 120 V/m n'étant que la valeur au sol (le champ moyen sur 60 km n'est que $360\ \text{kV}/60\ \text{km} = 6$ V/m).

### Q3
#### Solution
Les $2n$ charges $A_k$ sont réparties régulièrement sur le cercle de base du cône, de rayon $R = L\sin\alpha$, aux angles polaires $\theta_k = \pi k/n$. La distance entre deux charges vaut :

$$d_{kl} = 2R\left|\sin\frac{\theta_k-\theta_l}{2}\right| = 2L\sin\alpha\,\sin\frac{\pi|k-l|}{2n}$$

Potentiel créé en $A_1$ par les $2n-1$ autres charges ; en regroupant les couples de points symétriques par rapport au diamètre passant par $A_1$ (mêmes distances), et le point diamétralement opposé $A_{1+n}$, à la distance $2R$ :

$$V = \frac{q}{4\pi\varepsilon_0}\sum_{j=1}^{2n-1}\frac{1}{2L\sin\alpha\,\sin\frac{\pi j}{2n}}$$

$$V = \frac{q}{8\pi\varepsilon_0 L\sin\alpha}\left[1 + 2\sum_{k=1}^{n-1}\frac{1}{\sin\frac{\pi k}{2n}}\right]$$

Par identification avec $V = \dfrac{q}{p\,\pi\varepsilon_0 L\sin\alpha}\,G(n)$ :

$$\boxed{p = 8}$$

$$\boxed{G(n) = 1 + 2\sum_{k=1}^{n-1}\frac{1}{\sin\frac{\pi k}{2n}}}$$

Vérification : $G(3) = 1 + 2\left(\frac{1}{\sin\pi/6} + \frac{1}{\sin\pi/3}\right) = 5 + \frac{4}{\sqrt{3}} \approx 7{,}31$, cohérent avec la valeur $G(3) \approx \frac{38}{3\sqrt{3}} \approx 7{,}31$ donnée par l'énoncé.

Énergie d'interaction électrostatique du système total (sans champ extérieur) : chaque charge baigne dans le potentiel $V$ créé par les $2n-1$ autres, et $U = \frac{1}{2}\sum_i q_i V_i$ :

$$U = \frac{1}{2}(2n)\,qV$$

$$\boxed{U(\alpha) = \frac{n q^2 G(n)}{8\pi\varepsilon_0 L\sin\alpha}}$$

Si le système n'est soumis qu'à ce potentiel, l'équilibre minimise $U$ : $U \propto 1/\sin\alpha$ est minimale pour $\sin\alpha$ maximal, soit :

$$\boxed{\alpha_{\text{eq}} = \frac{\pi}{2}}$$

**Forme de l'éventail à l'équilibre** : l'éventail est plat, les fils horizontaux, les charges réparties dans le plan horizontal passant par $S$.

### Q4
#### Solution
Chaque fil, de masse $m$ ponctuelle à son milieu, décrit un cercle de rayon $\frac{L}{2}\sin\alpha$ autour de l'axe vertical. Énergie cinétique totale :

$$E_c = 2n \times \frac{1}{2}m\left(\frac{L}{2}\sin\alpha\,\dot\alpha\right)^2 = \frac{nmL^2}{4}\sin^2\alpha\,\dot\alpha^2$$

Lagrangien $\mathcal{L} = E_c - U(\alpha)$ avec $U(\alpha) = \dfrac{nq^2G(n)}{8\pi\varepsilon_0 L\sin\alpha}$. L'équation de Lagrange $\frac{d}{dt}\frac{\partial\mathcal{L}}{\partial\dot\alpha} - \frac{\partial\mathcal{L}}{\partial\alpha} = 0$ donne :

$$\boxed{\ddot\alpha + \cot\alpha\,\dot\alpha^{\,2} = \frac{q^2 G(n)\cos\alpha}{4\pi\varepsilon_0 m L^3\sin^4\alpha}}$$

Équilibre : $\cos\alpha = 0$, soit $\alpha_{\text{eq}} = \pi/2$ (cohérent avec Q3). Au voisinage, $\alpha = \pi/2 + \varepsilon$ avec $\sin\alpha \approx 1$, $\cos\alpha \approx -\varepsilon$, $\cot\alpha \approx -\varepsilon$ (terme $\varepsilon\dot\alpha^2$ du troisième ordre, négligeable) :

$$\ddot\varepsilon = -\frac{q^2 G(n)}{4\pi\varepsilon_0 m L^3}\,\varepsilon$$

Oscillateur harmonique de pulsation $\omega$ avec :

$$\omega^2 = \frac{q^2 G(n)}{4\pi\varepsilon_0 m L^3}$$

L'équilibre est **stable** (oscillations autour de $\pi/2$), et la période des petites oscillations vaut :

$$\boxed{T = \frac{2\pi}{\omega} = 2\pi\sqrt{\frac{4\pi\varepsilon_0 m L^3}{q^2 G(n)}}}$$

### Q5
#### Solution
Chaque charge $q$ est à la cote $z = L\cos\alpha$ au-dessus de $S$. Dans le champ terrestre $\vec E = -E_0\vec e_z$, son énergie potentielle extérieure vaut $qE_0L\cos\alpha$. L'énergie électrostatique totale est :

$$U_{\text{tot}}(\alpha) = \frac{nq^2G(n)}{8\pi\varepsilon_0 L\sin\alpha} + 2nqE_0L\cos\alpha$$

Équilibre : $\dfrac{dU_{\text{tot}}}{d\alpha} = 0$, soit :

$$\boxed{\frac{q^2G(n)\cos\alpha}{8\pi\varepsilon_0 L\sin^2\alpha} = -2qE_0L\sin\alpha}$$

Pour $q < 0$ (charge négative, force électrique ascendante), avec $q = -|q|$ :

$$\boxed{\tan\alpha\,\sin^2\alpha = \frac{|q|\,G(n)}{16\pi\varepsilon_0 E_0 L^2}}$$

**Variations qualitatives de l'ouverture d'équilibre** $\alpha$ :

- $|q|$ augmente $\Rightarrow$ $\alpha$ augmente (l'éventail s'ouvre) ;
- $n$ augmente ($G(n)$ croît) $\Rightarrow$ $\alpha$ augmente ;
- $L$ augmente $\Rightarrow$ $\alpha$ diminue (la répulsion, en $1/L$, faiblit devant le couple du champ, en $L$) ;
- $E_0$ augmente $\Rightarrow$ $\alpha$ diminue (le champ plaque l'éventail vers la verticale).

Application numérique : $\alpha = 30°$, $2n = 6$ donc $n = 3$, $L = 1$ m, $G(3) \approx \frac{38}{3\sqrt{3}} \approx 7{,}3$, $E_0 = 120$ V/m :

$$|q| = \frac{16\pi\varepsilon_0 E_0 L^2\sin^3\alpha}{G(n)\cos\alpha}$$

$$|q| \approx \frac{16\pi \times 8{,}9\times10^{-12} \times 120 \times (0{,}5)^3}{7{,}3 \times 0{,}866} \approx 1{,}1\times10^{-9}\ \text{C}$$

$$\boxed{q \approx -1\ \text{nC}\ \text{(de l'ordre du nanocoulomb en valeur absolue, négative pour soulever)}}$$

### Q6
#### Solution
La force électrique s'exerçant sur l'araignée (transmise par les $2n$ fils) vaut, en module, $F = 2n|q|E_0$. Par fil, avec $|q|$ de l'ordre du nanocoulomb :

$$f = |q|E_0 \approx 10^{-9} \times 120 \approx 1{,}2\times10^{-7}\ \text{N}$$

Les plus petites araignées (Q1, $d = 2$ mm) ont un poids $mg \approx 4\times10^{-5}$ N. Nombre de fils nécessaires pour soulever :

$$N_{\min} = \frac{mg}{|q|E_0} \approx \frac{4\times10^{-5}}{1{,}2\times10^{-7}}$$

$$\boxed{N_{\min} \approx 3\times10^{2}\ \text{fils} \sim 300\text{--}400\ \text{fils}}$$

**Commentaire** : une araignée ne fabrique que quelques dizaines de fils (avec 30 fils, $F \approx 3{,}6\times10^{-6}$ N, soit environ dix fois trop peu). Au champ normal du sol ($E_0 = 120$ V/m), la force électrique seule ne peut donc pas soulever l'araignée : le décollage exige un champ localement très supérieur — c'est l'effet de pointe (sommet des arbres, mât du Beagle) — et/ou les courants d'air ascendants ($U \sim 0{,}1$ m/s).

### Q7
#### Solution
Dans l'air assimilé au vide et sans charge, le potentiel vérifie l'équation de Laplace. En coordonnées polaires $(r,\theta)$ :

$$\Delta V = \frac{1}{r}\frac{\partial}{\partial r}\left(r\frac{\partial V}{\partial r}\right) + \frac{1}{r^2}\frac{\partial^2 V}{\partial\theta^2} = 0$$

Séparation $V(r,\theta) = f(r)\,g(\theta)$ :

$$\frac{r^2f'' + rf'}{f} = -\frac{g''}{g} = \omega^2$$

soit le système :

$$g'' + \omega^2 g = 0$$

$$r^2f'' + rf' - \omega^2 f = 0$$

Les conditions aux limites $V(r,0) = V(r,\varphi) = V_0$ (constante) s'écrivent, en posant $V = \tilde V + \tilde V_1$ avec $\tilde V_1$ nul au bord, $g(0) = g(\varphi) = 0$ : $g(\theta) = \sin(\omega\theta)$ et $\sin(\omega\varphi) = 0$, d'où $\omega = \omega_n = n\pi/\varphi$. L'équation de $f$ (équation d'Euler) admet $f_n(r) = r^{\omega_n}$. D'où :

$$\boxed{V(r,\theta) = \tilde V + \sum_{n=1}^{+\infty} a_n\, r^{n\pi/\varphi}\sin\frac{n\pi\theta}{\varphi}}$$

$$\boxed{\omega_n = \frac{n\pi}{\varphi}, \qquad n \in \mathbb{N}^*}$$

### Q8
#### Solution
Au voisinage du sommet, le terme $n=1$ est prépondérant : $V \approx \tilde V + a\,r^{\pi/\varphi}\sin\frac{\pi\theta}{\varphi}$. Le champ $\vec E = -\overrightarrow{\mathrm{grad}}\,V$ a pour composantes polaires :

$$E_r = -\frac{\partial V}{\partial r} = -a\frac{\pi}{\varphi}\,r^{\pi/\varphi-1}\sin\frac{\pi\theta}{\varphi}$$

$$E_\theta = -\frac{1}{r}\frac{\partial V}{\partial\theta} = -a\frac{\pi}{\varphi}\,r^{\pi/\varphi-1}\cos\frac{\pi\theta}{\varphi}$$

D'où le module :

$$\boxed{|\vec E(M)| = \frac{\pi|a|}{\varphi}\, r^{\pi/\varphi - 1}}$$

Le champ peut devenir très important quand $M \to O$ si l'exposant est strictement négatif :

$$\frac{\pi}{\varphi} - 1 < 0$$

$$\boxed{\varphi > \pi}$$

**Condition** : le coin d'air doit être obtus ($\varphi > \pi$), c'est-à-dire que le conducteur forme une **pointe aiguë** — c'est l'effet de pointe, qui concentre le champ au sommet.

## Partie II — Propriétés mécaniques des fils d'araignée

### Q9
#### Solution
Loi de Hooke : $\dfrac{\Delta\ell}{\ell_0} = \dfrac{F}{ES_0}$, donc $F = \dfrac{ES_0}{\ell_0}\,\Delta\ell$. Par analyse dimensionnelle, $[E] = \dfrac{[F]}{[S]} = \mathsf{M}\mathsf{L}^{-1}\mathsf{T}^{-2}$ :

$$\boxed{[E] = \text{Pa} = \text{N}\cdot\text{m}^{-2}\ \text{(pression, ou contrainte)}}$$

Le fil se comporte comme un ressort de constante de raideur :

$$\boxed{k = \frac{ES_0}{\ell_0}}$$

### Q10
#### Solution
Géométrie du V : chaque moitié du fil a pour longueur $\ell = \sqrt{(\ell_0/2)^2 + h^2}$, l'allongement total vaut $\Delta\ell = 2\ell - \ell_0$, et la tension (loi de Hooke) vaut $T = ES_0\,\Delta\ell/\ell_0$. L'équilibre du point $C$ (masse $m$) s'écrit $2T\sin\beta = mg$ avec $\sin\beta = h/\ell$.

Pour $m$ faible, $h \ll \ell_0$ : $\ell \approx \dfrac{\ell_0}{2} + \dfrac{h^2}{\ell_0}$, donc $\Delta\ell \approx \dfrac{2h^2}{\ell_0}$ et $\sin\beta \approx \dfrac{2h}{\ell_0}$. La tension vaut alors :

$$T \approx \frac{2ES_0h^2}{\ell_0^2}$$

et l'équilibre vertical donne :

$$2T\cdot\frac{2h}{\ell_0} = mg$$

$$8ES_0\frac{h^3}{\ell_0^3} = mg$$

$$\boxed{h = \left(\frac{mg\ell_0^3}{8ES_0}\right)^{1/3}\quad\Longrightarrow\quad h \propto m^{1/3}}$$

**Loi de puissance** : $h \propto m^{1/3}$.

### Q11
#### Solution
La loi $h = C\,m^{1/3}$ avec $C = \left(\frac{g\ell_0^3}{8ES_0}\right)^{1/3}$ donne, en logarithmes :

$$\ln h = \frac{1}{3}\ln m + \ln C$$

Sur la figure 5 tracée en échelles logarithmiques, la compatibilité avec l'expérience se vérifie donc à ce que le nuage de points s'aligne sur une **droite de pente $1/3$** (lecture des $\ln$ avec le graphe de la figure 9 du formulaire).

La constante de raideur du ressort équivalent au fil est $k = ES_0/\ell_0$ (Q9). En exploitant un point $(m,h)$ lu sur la figure 5, avec $T = \dfrac{mg\ell_0}{4h}$ et $\Delta\ell = \dfrac{2h^2}{\ell_0}$ (Q10) :

$$k = \frac{T}{\Delta\ell} = \frac{mg\ell_0^2}{8h^3}$$

$$\boxed{E = \frac{k\ell_0}{S_0} = \frac{mg\ell_0^3}{8\pi a^2 h^3}}$$

avec $\ell_0 = 5$ cm et $a = 5\ \mu$m, soit $S_0 = \pi a^2 \approx 7{,}9\times10^{-11}$ m². La valeur numérique de $E$ se déduit du point $(m,h)$ lu sur la figure 5 ; c'est un module de l'ordre du GPa, cohérent avec les données de la partie III ($E = 6$ GPa). **Limite** : la figure 5 étant une image non OCRisée dans la source textuelle, la valeur numérique exacte de $E$ n'est pas extractible ; méthode et formule sont données (limite signalée dans la revue).

### Q12
#### Solution
Le fil tendu (masse négligée, raideur $k$, allongement $\ell$) emmagasine $\frac{1}{2}k\ell^2$ ; au relâchement, cette énergie devient l'énergie cinétique de l'araignée $\frac{1}{2}mv_{\max}^2$, et la force maximale vaut $k\ell = ma_{\max}$. En combinant :

$$\ell = \frac{v_{\max}^2}{a_{\max}}$$

$$k = \frac{ma_{\max}}{\ell} = \frac{ma_{\max}^2}{v_{\max}^2}$$

Application numérique ($m = 7$ mg, $v_{\max} = 3$ m/s, $a_{\max} = 800$ m/s²) :

$$\ell \approx \frac{3^2}{800} \approx 1{,}1\times10^{-2}\ \text{m} \approx 1\ \text{cm}$$

$$\boxed{k \approx \frac{7\times10^{-6}\times 800^2}{3^2} \approx 0{,}50\ \text{N/m}}$$

La puissance mécanique instantanée $P = Fv = (k\ell)v$ est maximale à la vitesse maximale :

$$\boxed{P_{\max} = m\,a_{\max}v_{\max} \approx 7\times10^{-6}\times 800\times 3 \approx 1{,}7\times10^{-2}\ \text{W} \approx 17\ \text{mW}}$$

Masse de muscle nécessaire, avec la puissance massique $P = 326$ W/kg :

$$m_{\text{muscle}} = \frac{P_{\max}}{P} \approx \frac{1{,}68\times10^{-2}}{326} \approx 5\times10^{-5}\ \text{kg} \approx 50\ \mu\text{g}$$

$$\boxed{m_{\text{muscle}} \approx 5\times10^{-5}\ \text{kg} \ll m = 7\ \text{mg}\ \text{(moins de 1\,\% de la masse)}}$$

**Conclusion** : il suffit d'environ 50 µg de muscle à l'araignée pour fournir cette puissance, soit moins de 1 % de sa masse : le processus de capture est énergétiquement réalisable par l'araignée seule, sans aide extérieure.

### Q13
#### Solution
Spiderman est un pendule simple de longueur $\ell = 25$ m. Notons $\theta$ l'angle du fil avec la verticale descendante ; conditions initiales $\theta(0) = \pi/2$, $\dot\theta(0) = 0$. Le théorème de la résultante cinétique sur la masse $m$ (fil inextensible, tension $\vec T$) donne :

— selon la tangente :

$$m\ell\ddot\theta = -mg\sin\theta$$

— selon la normale :

$$T - mg\cos\theta = m\ell\dot\theta^2$$

La conservation de l'énergie mécanique (repos à $\theta = \pi/2$) donne $\frac{1}{2}m\ell^2\dot\theta^2 - mg\ell\cos\theta = 0$, soit :

$$\dot\theta^2 = \frac{2g}{\ell}\cos\theta$$

La tension vaut donc $T = mg\cos\theta + m\ell\dot\theta^2 = 3mg\cos\theta$, maximale au passage au plus bas ($\theta = 0$) :

$$\boxed{T_{\max} = 3mg = 3\times 75\times 10 = 2250\ \text{N} \approx 2{,}3\times10^{3}\ \text{N}}$$

### Q14
#### Solution
$N$ ressorts identiques de raideur $k$ en parallèle subissent le même allongement et leurs forces s'ajoutent :

$$\boxed{k_{\text{eq}} = Nk}$$

Un filament de section $S = \pi a^2$ et de module $E$ a pour raideur $k = ES/\ell$ ; la déformation relative maximale de 1 % impose, pour soutenir la tension $T_{\max}$ de Q13 :

$$T_{\max} = N\,ES \times 0{,}01$$

$$N \geq \frac{T_{\max}}{0{,}01\,E\pi a^2}$$

Avec $E = 10$ GPa (module de la soie, cf. partie III où $E = 6$ GPa ; l'extraction textuelle de l'énoncé indique « 10 MPa », valeur incohérente avec la soie et avec la question — point signalé dans la revue) et $a = 5\ \mu$m :

$$N \approx \frac{2250}{0{,}01 \times 10^{10} \times \pi \times (5\times10^{-6})^2} \approx 2{,}9\times10^{5}$$

Le diamètre du faisceau de $N$ filaments de rayon $a$ vaut :

$$d = 2a\sqrt{N} \approx 2\times5\times10^{-6}\times\sqrt{2{,}9\times10^{5}} \approx 5\times10^{-3}\ \text{m} \approx 5\ \text{mm}$$

$$\boxed{N \approx 3\times10^{5}\ \text{filaments}}$$

$$\boxed{d \sim 5\ \text{mm} \sim \text{le centimètre}}$$

**Cohérence** : oui, à l'ordre de grandeur — le diamètre de l'ordre du centimètre des fils de Spiderman dans les films est compatible avec les quelques $3\times10^5$ filaments de soie de 5 µm de rayon assemblés en parallèle.

## Partie III — Produire de la musique avec des fils d'araignée

### Q15
#### Solution
Par définition de l'angle $\alpha(x,t)$ que fait le fil avec l'horizontale :

$$ds = \sqrt{dx^2 + dz^2} = dx\sqrt{1+\left(\frac{\partial z}{\partial x}\right)^2}$$

$$\cos\alpha = \frac{dx}{ds} = \frac{1}{\sqrt{1+(\partial z/\partial x)^2}}$$

$$\sin\alpha = \frac{dz}{ds} = \frac{\partial z/\partial x}{\sqrt{1+(\partial z/\partial x)^2}}$$

À l'ordre 1 en faible pente ($|\partial z/\partial x| \ll 1$) : $ds \approx dx$, $\cos\alpha \approx 1$, $\sin\alpha \approx \dfrac{\partial z}{\partial x}$.

Théorème de la résultante cinétique appliqué à la portion $[x, x+dx]$, de masse $\mu\,dx$, en projection sur $\vec e_x$ (seules les composantes $T_x$ interviennent) :

$$T_x(x+dx,t) - T_x(x,t) = 0$$

$$\boxed{\frac{\partial T_x}{\partial x} = 0\ \Rightarrow\ T_x(x,t)\ \text{indépendant de } x}$$

Comme $T_z = T\sin\alpha$ est du premier ordre en la pente, la norme $T = \sqrt{T_x^2 + T_z^2} \approx T_x$ est, à l'ordre 1, **constante le long du fil** :

$$\boxed{T(x,t) = T = \text{constante}}$$

### Q16
#### Solution
Projection du TRC sur $\vec e_z$, avec $T_z \approx T\,\dfrac{\partial z}{\partial x}$ :

$$T_z(x+dx,t) - T_z(x,t) = \mu\,dx\,\frac{\partial^2 z}{\partial t^2}$$

$$\frac{\partial}{\partial x}\left(T\frac{\partial z}{\partial x}\right) = \mu\frac{\partial^2 z}{\partial t^2}$$

$T$ étant uniforme (Q15) :

$$\boxed{\frac{\partial^2 z}{\partial t^2} = c^2\frac{\partial^2 z}{\partial x^2},\qquad c = \sqrt{\frac{T}{\mu}}}$$

$c$ est la **célérité des ondes transverses** le long du fil.

### Q17
#### Solution
Pour $z(x,t) = f(x-ct) + g(x+ct)$, en notant $u = x-ct$ et $v = x+ct$ :

$$\frac{\partial^2 z}{\partial t^2} = c^2 f''(u) + c^2 g''(v)$$

$$\frac{\partial^2 z}{\partial x^2} = f''(u) + g''(v)$$

L'équation de d'Alembert est bien vérifiée. **Interprétation** : $f(x-ct)$ est une onde progressive se propageant vers les $x$ croissants à la vitesse $c$ ; $g(x+ct)$ se propage vers les $x$ décroissants.

### Q18
#### Solution
Les extrémités du fil sont fixes : $z(0,t) = 0$ et $z(\ell,t) = 0$. Avec $z(x,t) = Ae^{j(\omega t - kx)} + Be^{j(\omega t + kx)}$ :

En $x = 0$ : $A + B = 0$, donc :

$$\boxed{B = -A}$$

En $x = \ell$ : $A(e^{-jk\ell} - e^{jk\ell}) = -2jA\sin(k\ell) = 0$, donc $\sin(k\ell) = 0$ :

$$\boxed{k_p = \frac{p\pi}{\ell},\ p\in\mathbb{N}^* \qquad\text{et}\qquad \omega_p = ck_p = \frac{p\pi c}{\ell}}$$

Il s'agit d'**ondes stationnaires** : superposition de deux ondes progressives de même amplitude et de même fréquence se propageant en sens opposés (onde incidente et onde réfléchie), présentant des nœuds fixes — ici les deux extrémités.

### Q19
#### Solution
La note fondamentale correspond au mode $p = 1$ : $f_1 = \dfrac{\omega_1}{2\pi} = \dfrac{c}{2\ell} = \dfrac{1}{2\ell}\sqrt{\dfrac{T}{\mu}}$. D'où :

$$T = 4\ell^2 f^2\mu$$

$$T = 4\times(13)^2\times(300)^2\times 0{,}5\times10^{-6}\ \text{kg/m} \approx 30\ \text{N}$$

$$\boxed{T \approx 30\ \text{N} > T_e \approx 10\ \text{N}}$$

**Conclusion** : la tension nécessaire pour jouer 300 Hz avec ce fil ($\ell = 13$ m, $\mu = 0{,}5$ mg/m) dépasse la limite du régime élastique ($\approx 10$ N) : la corde ne peut pas vibrer à cette fréquence dans son régime élastique — elle plastifierait (voire romprait).

### Q20
#### Solution
On injecte la forme $z = e^{j(\omega t - kx)}$ dans l'équation (2), $\mu\dfrac{\partial^2 z}{\partial t^2} - T\dfrac{\partial^2 z}{\partial x^2} + \dfrac{E\pi a^4}{4}\dfrac{\partial^4 z}{\partial x^4} = 0$ :

$$-\mu\omega^2 + Tk^2 + \frac{E\pi a^4}{4}k^4 = 0$$

$$\boxed{\omega^2 = \frac{T}{\mu}k^2 + \frac{E\pi a^4}{4\mu}k^4}$$

C'est la **relation de dispersion** de la corde raide. Avec les modes $k_n = n\pi/\ell$ et $\omega_n = 2\pi f_n$ :

$$(2\pi f_n)^2 = \frac{T}{\mu}\frac{n^2\pi^2}{\ell^2}\left(1 + \frac{E\pi a^4}{4T}\frac{n^2\pi^2}{\ell^2}\right)$$

$$\boxed{f_n = \frac{nc}{2\ell}\sqrt{1 + Bn^2}}$$

$$\boxed{B = \frac{\pi^3 E a^4}{4T\ell^2}}$$

$B$ (qui croît avec $n$) mesure l'**inharmonicité** de la corde : les hautes fréquences propres sont décalées vers le haut par rapport à la progression harmonique $f_n = nc/2\ell$.

**Comparaison** à $T$ et $\ell$ fixés, soie d'araignée ($E = 6{,}0$ GPa, $a = 350\ \mu$m) contre corde classique ($E = 2{,}5$ GPa, $a = 400\ \mu$m), avec $B \propto Ea^4$ :

$$\frac{B_{\text{araignée}}}{B_{\text{classique}}} = \frac{6{,}0}{2{,}5}\times\left(\frac{350}{400}\right)^4 \approx 2{,}4\times 0{,}59 \approx 1{,}4$$

**Conclusion** : la corde en soie d'araignée est nettement plus raide (inharmonicité supérieure d'environ 40 %) ; son spectre comporte de nombreux pics d'amplitude importante à hautes fréquences, décalés vers l'aigu — d'où le timbre exceptionnel de la corde de violon en soie d'araignée.

## Bilan

- **Partie I (électrostatique)** : modèle atmosphérique $E_0 = 120$ V/m $\Rightarrow$ $\sigma = \varepsilon_0E_0 \approx -1$ nC/m², mais $U_{\text{modèle}} = 7{,}2$ MV $\gg$ 360 kV mesurés (modèle non quantitatif). Éventail de $2n$ charges : $p = 8$, $G(n) = 1 + 2\sum_{k=1}^{n-1} 1/\sin(\pi k/2n)$, $U = nq^2G(n)/(8\pi\varepsilon_0L\sin\alpha)$, équilibre plat $\alpha = \pi/2$, période des petites oscillations $T = 2\pi\sqrt{4\pi\varepsilon_0mL^3/(q^2G(n))}$. Avec le champ terrestre : $\tan\alpha\sin^2\alpha = |q|G(n)/(16\pi\varepsilon_0E_0L^2)$, d'où $q \approx -1$ nC pour $\alpha = 30°$, $2n = 6$, $L = 1$ m. Force au sol par fil $\approx 1{,}2\times10^{-7}$ N ; soulever une petite araignée ($mg \approx 4\times10^{-5}$ N) demanderait $\sim 300$ fils — impossible sans effet de pointe. Effet de pointe : Laplace en polaires, $V = \tilde V + \sum a_n r^{n\pi/\varphi}\sin(n\pi\theta/\varphi)$, $|\vec E| \propto r^{\pi/\varphi - 1}$ diverge si $\varphi > \pi$ (pointe aiguë).
- **Partie II (mécanique du fil)** : $[E] = $ Pa, ressort équivalent $k = ES_0/\ell_0$ ; fil en V : $h = (mg\ell_0^3/(8ES_0))^{1/3}$ donc $h \propto m^{1/3}$ (pente 1/3 en log-log), $E = mg\ell_0^3/(8\pi a^2h^3)$ ; araignée catapulte : $\ell = v_{\max}^2/a_{\max} \approx 1{,}1$ cm, $k \approx 0{,}50$ N/m, $P_{\max} = ma_{\max}v_{\max} \approx 17$ mW, masse de muscle $\approx 50\ \mu$g $\ll 7$ mg (faisable seule) ; Spiderman : $T_{\max} = 3mg = 2250$ N, $N \geq T_{\max}/(0{,}01E\pi a^2) \approx 2{,}9\times10^5$ filaments, diamètre $\sim 5$ mm $\sim$ cm (cohérent).
- **Partie III (ondes)** : fil tendu, $T$ uniforme, équation de d'Alembert $c = \sqrt{T/\mu}$, solutions $f(x-ct) + g(x+ct)$, ondes stationnaires $k_p = p\pi/\ell$, $\omega_p = p\pi c/\ell$ ; 300 Hz avec $\ell = 13$ m et $\mu = 0{,}5$ mg/m exige $T \approx 30$ N $> T_e \approx 10$ N (hors régime élastique) ; corde raide : $\omega^2 = (T/\mu)k^2 + (E\pi a^4/4\mu)k^4$, $f_n = \frac{nc}{2\ell}\sqrt{1+Bn^2}$ avec $B = \pi^3Ea^4/(4T\ell^2)$, et $B_{\text{araignée}}/B_{\text{classique}} \approx 1{,}4$ (timbre riche en hautes fréquences).
- **Méthodes à retenir** : théorème de Gauss au sol ; sommation discrète de potentiels avec regroupement par symétrie ; lagrangien à un degré de liberté pour les petites oscillations ; loi de Hooke + géométrie pour la loi de puissance ; conservation de l'énergie pour le pendule ; TRC sur un élément de fil pour d'Alembert ; injection d'onde plane pour la dispersion.
- **Limites de la source** : figure 5 (mesures $h(m)$) et figure 9 du formulaire non OCRisées → Q11 traitée par la méthode (pente 1/3, formule de $E$), valeur numérique non extractible ; extraction « 10 MPa » en Q14 ramenée à 10 GPa (cohérent avec la soie et la question) ; ces points sont détaillés dans la revue.
