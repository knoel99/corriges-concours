# Mines-Ponts MP — Physique 2 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/7b1f78f9583330173f57cc33db1fbceaa06b4cf5#diff-57c31f867d8e016e5dc344c8fe4268f901366968c9d031084c4b8d81ff3cab59) |

## Présentation du sujet

Épreuve de Physique II, filière MP, session 2022 du concours commun Mines-Ponts (durée 3 h, calculatrice et tout dispositif électronique interdits ; énoncé de 8 pages, formulaire compris). Le problème, « À propos des araignées », comporte **trois parties indépendantes et 20 questions** :

- **Partie I — Des araignées volantes** (Q1 à Q8) : électrostatique — modèle « condensateur plan » de l'atmosphère (champ au sol $E_0 = 120$ V/m, ionosphère à $z_0 = 60$ km), éventail de $2n$ fils de soie chargés modélisé par un cône (potentiel, énergie d'interaction, équilibre, petites oscillations), force de lévitation, puis effet de pointe au voisinage d'un coin conducteur (équation de Laplace en coordonnées polaires) ;
- **Partie II — Propriétés mécaniques des fils d'araignée** (Q9 à Q14) : loi de Hooke d'un fil (dimension du module de Young, ressort équivalent), fil tendu chargé en son milieu (loi de puissance $h \propto m^{1/3}$), araignée catapulte *Hyptiote cavatus* (allongement, raideur, puissance musculaire), pendule de Spiderman (tension maximale $3mg$) et nombre minimal de filaments ;
- **Partie III — Produire de la musique avec des fils d'araignée** (Q15 à Q20) : ondes transverses d'un fil tendu (équation de d'Alembert, célérité $c = \sqrt{T/\mu}$), ondes stationnaires, tension pour une note de 300 Hz, puis corde raide (relation de dispersion, fréquences propres $f_n = \frac{nc}{2\ell}\sqrt{1+Bn^2}$, inharmonicité).

## Partie I — Des araignées volantes

### Q1
#### Solution
Schématisation sphérique : diamètre $d$ de l'ordre de quelques mm (2 à 7 mm), masse volumique voisine de celle de l'eau $\rho \approx \rho_e = 1{,}0\times10^3$ kg/m³. Prenons $d \approx 4$ mm, soit un rayon $r \approx 2$ mm :

$$m_g \approx \rho\,\frac{4}{3}\pi r^3$$

$$\boxed{m_g \approx 1{,}0\times10^3 \times \frac{4}{3}\pi \times (2\times10^{-3})^3\ \text{kg} \approx 3\times10^{-5}\ \text{kg}}$$

Pour les diamètres extrêmes de 2 et 7 mm, on obtient respectivement $4\times10^{-6}$ kg et $2\times10^{-4}$ kg.

### Q2
#### Solution
On applique le théorème de Gauss à un petit cylindre à cheval sur le sol conducteur. Le champ est nul dans le sol et tangent à la paroi latérale. Sur la face supérieure, la normale sortante est dirigée vers le haut et le champ vers le bas. Pour une aire de base $S$, le flux vaut donc $-E_0S=\sigma S/\varepsilon_0$.

$$\sigma = -\varepsilon_0 E_0 \approx -8{,}9\times10^{-12}\times120\ \text{C}\cdot\text{m}^{-2}$$

$$\boxed{\sigma \approx -1\ \text{nC}\cdot\text{m}^{-2}}$$

Dans le modèle condensateur plan à champ uniforme, la différence de potentiel prédite est :

$$U_{\text{modèle}} = E_0 z_0 = 7{,}2\ \text{MV} \approx 7\ \text{MV}$$

La mesure donne 360 kV, soit un facteur 20 de moins. Le champ moyen sur 60 km vaut $360\ \text{kV}/60\ \text{km} = 6$ V/m, contre 120 V/m au sol. Cette mesure exclut un champ uniforme et ne suffit pas à déterminer son profil avec l'altitude.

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

L'autre écriture de $G(n)-1$ dans l'énoncé se retrouve par le changement d'indice $k\mapsto n-k$, qui transforme la somme des inverses des cosinus en celle des inverses des sinus.

Vérification : $G(3) = 1 + 2\left(\frac{1}{\sin(\pi/6)} + \frac{1}{\sin(\pi/3)}\right) = 5 + \frac{4}{\sqrt{3}} \approx 7{,}31$, cohérent avec la valeur $G(3) \approx \frac{38}{3\sqrt{3}} \approx 7{,}31$ donnée par l'énoncé.

En sommant les énergies $qV$ sur les $2n$ charges, on compte deux fois chaque paire. L'énergie d'interaction sans champ extérieur vaut donc

$$U = \frac{1}{2}(2n)\,qV$$

$$\boxed{U(\alpha) = \frac{n q^2 G(n)}{8\pi\varepsilon_0 L\sin\alpha}}$$

Si le système n'est soumis qu'à ce potentiel, l'équilibre minimise $U$ : $U \propto 1/\sin\alpha$ est minimale pour $\sin\alpha$ maximal, soit :

$$\boxed{\alpha_{\text{eq}} = \frac{\pi}{2}}$$

**Forme de l'éventail à l'équilibre** : l'éventail est plat, les fils horizontaux, les charges réparties dans le plan horizontal passant par $S$.

### Q4
#### Solution
À azimut fixe, le milieu de chaque fil décrit un arc de cercle de centre $S$ et de rayon $L/2$ dans un plan vertical. Sa vitesse a pour module $(L/2)|\dot\alpha|$. L'énergie cinétique totale vaut donc

$$E_c = 2n \times \frac{1}{2}m\left(\frac{L}{2}\dot\alpha\right)^2 = \frac{nmL^2}{4}\dot\alpha^2.$$

Le point $S$ est fixe et les fils sont inextensibles. Les liaisons idéales ne travaillent donc pas. En dérivant l'énergie mécanique constante $E_c+U(\alpha)$ avec le potentiel de Q3, on obtient

$$\dot\alpha\left(\frac{nmL^2}{2}\ddot\alpha-\frac{nq^2G(n)\cos\alpha}{8\pi\varepsilon_0 L\sin^2\alpha}\right)=0.$$

On simplifie par $\dot\alpha$ pendant le mouvement et on prolonge par continuité aux points de rebroussement.

$$\boxed{\ddot\alpha = \frac{q^2 G(n)\cos\alpha}{4\pi\varepsilon_0 m L^3\sin^2\alpha}}$$

On retrouve l'équilibre $\alpha_{\text{eq}} = \pi/2$. En posant $\alpha = \pi/2+\varepsilon$, on a au premier ordre $\sin\alpha \approx 1$ et $\cos\alpha \approx -\varepsilon$. Il vient

$$\ddot\varepsilon = -\frac{q^2 G(n)}{4\pi\varepsilon_0 m L^3}\,\varepsilon$$

Oscillateur harmonique de pulsation $\omega$ avec :

$$\omega^2 = \frac{q^2 G(n)}{4\pi\varepsilon_0 m L^3}$$

L'équilibre est **stable** (oscillations autour de $\pi/2$), et la période des petites oscillations vaut :

$$\boxed{T = \frac{2\pi}{\omega} = 2\pi\sqrt{\frac{4\pi\varepsilon_0 m L^3}{q^2 G(n)}}}$$

### Q5
#### Solution
Chaque charge $q$ est à la cote $z = L\cos\alpha$ au-dessus de $S$. Dans le champ terrestre $\vec E = -E_0\hat e_z$, son énergie potentielle extérieure vaut $qE_0L\cos\alpha$. L'énergie électrostatique totale est :

$$U_{\text{tot}}(\alpha) = \frac{nq^2G(n)}{8\pi\varepsilon_0 L\sin\alpha} + 2nqE_0L\cos\alpha$$

Équilibre : $\dfrac{dU_{\text{tot}}}{d\alpha} = 0$, soit :

$$\boxed{\frac{q^2G(n)\cos\alpha}{8\pi\varepsilon_0 L\sin^2\alpha} = -2qE_0L\sin\alpha}$$

Pour $q < 0$ (charge négative, force électrique ascendante), avec $q = -|q|$ :

$$\boxed{\tan\alpha\,\sin^2\alpha = \frac{|q|\,G(n)}{16\pi\varepsilon_0 E_0 L^2}}$$

Sur $]0,\pi/2[$, le produit $\tan\alpha\,\sin^2\alpha$ croît strictement de zéro à l'infini.

À $k$ fixé, $\pi k/(2n)$ diminue quand $n$ augmente, donc son sinus diminue aussi sur cet intervalle. Chaque terme de la somme de Q3 augmente et un terme positif s'ajoute à chaque passage de $n$ à $n+1$. Ainsi $G(n)$ croît.

**Variations qualitatives de l'ouverture d'équilibre** $\alpha$ :

- $|q|$ augmente $\Rightarrow$ $\alpha$ augmente (l'éventail s'ouvre) ;
- $n$ augmente ($G(n)$ croît) $\Rightarrow$ $\alpha$ augmente ;
- $L$ augmente $\Rightarrow$ $\alpha$ diminue (le couple de répulsion, en $1/L$, faiblit devant le couple du champ, en $L$) ;
- $E_0$ augmente $\Rightarrow$ $\alpha$ diminue (le champ plaque l'éventail vers la verticale).

Application numérique : $\alpha = 30^\circ$, $2n = 6$ donc $n = 3$, $L = 1$ m, $G(3) \approx \frac{38}{3\sqrt{3}} \approx 7{,}3$, $E_0 = 120$ V/m :

$$|q| = \frac{16\pi\varepsilon_0 E_0 L^2\sin^3\alpha}{G(n)\cos\alpha}$$

$$|q| \approx \frac{16\pi \times 8{,}9\times10^{-12} \times 120 \times (0{,}5)^3}{7{,}3 \times 0{,}866} \approx 1{,}1\times10^{-9}\ \text{C}$$

$$\boxed{q \approx -1\ \text{nC}}$$

### Q6
#### Solution
Les répulsions entre charges sont internes au système. Le champ terrestre exerce sur les $2n$ charges une force résultante ascendante de module $F=2n|q|E_0$. Cette force est transmise à l'araignée par les fils à l'équilibre. Pour $|q|=1$ nC par fil,

$$f=|q|E_0=1{,}2\times10^{-7}\ \text{N}\approx 1\times10^{-7}\ \text{N}.$$

Les six fils de Q5 fournissent donc environ $7\times10^{-7}$ N. Pour les plus petites araignées (Q1, diamètre 2 mm), le poids est $m_g g\approx 4\times10^{-5}$ N. Au décollage, en négligeant le poids des fils, leur nombre $N$ doit vérifier

$$N > \frac{m_g g}{|q|E_0} \approx \frac{4\times10^{-5}}{1{,}2\times10^{-7}}.$$

$$\boxed{N_{\min}\approx 3\times10^{2}\ \text{fils}}$$

**Commentaire** : une araignée ne fabrique que quelques dizaines de fils (avec 30 fils, $F \approx 4\times10^{-6}$ N, soit environ dix fois trop peu). Au champ normal du sol ($E_0 = 120$ V/m), la force électrique seule ne peut donc pas soulever l'araignée : le décollage exige un champ localement très supérieur — c'est l'effet de pointe (sommet des arbres, mât du Beagle) — et/ou les courants d'air ascendants ($U \sim 0{,}1$ m/s).

### Q7
#### Solution
Dans l'air sans charge, le flux du champ électrique à travers un petit secteur cylindrique de hauteur unité, entre $r$ et $r+dr$ et entre $\theta$ et $\theta+d\theta$, est nul.

Les deux arcs ont pour longueurs $r\,d\theta$ et $(r+dr)\,d\theta$, les deux côtés radiaux pour longueur $dr$. En divisant le bilan de flux par $dr\,d\theta$, on obtient à la limite

$$\partial_r(rE_r)+\partial_\theta E_\theta=0.$$

Avec $E_r=-\partial_r V$ et $E_\theta=-\partial_\theta V/r$ d'après le gradient du formulaire, on retrouve l'équation de Laplace

$$\Delta V = \frac{1}{r}\frac{\partial}{\partial r}\left(r\frac{\partial V}{\partial r}\right) + \frac{1}{r^2}\frac{\partial^2 V}{\partial\theta^2} = 0$$

Pour imposer des valeurs nulles sur les deux faces, on sépare les variables dans $V-V_0=f(r)g(\theta)$. Les deux termes ci-dessous dépendent de variables différentes et sont donc constants.

$$\frac{r^2 f''+rf'}{f}=-\frac{g''}{g}=\lambda.$$

L'équation angulaire $g''+\lambda g=0$ est assortie des conditions $g(0)=g(\varphi)=0$. En multipliant par $g$ et en intégrant par parties pour une solution réelle non nulle, on trouve

$$\lambda\int_0^\varphi g^2\,d\theta=\int_0^\varphi (g')^2\,d\theta>0.$$

On pose donc $\lambda=\omega^2$ avec $\omega>0$. À un facteur près, $g(\theta)=\sin(\omega\theta)$, et $\sin(\omega\varphi)=0$ impose

$$\boxed{\omega_n=\frac{n\pi}{\varphi},\qquad n\in\mathbb N^*.}$$

L'équation radiale est $r^2 f''+rf'-\omega_n^2 f=0$. En posant $r=r_0 e^u$ avec $r_0>0$ et $F(u)=f(r_0e^u)$, on obtient $F''=r^2 f''+rf'=\omega_n^2 F$.

Les deux solutions indépendantes de l'équation radiale sont donc $r^{\omega_n}$ et $r^{-\omega_n}$. La seconde est exclue car le potentiel reste fini au sommet.

Par superposition des modes réguliers, avec $\tilde V=V_0$, on obtient

$$\boxed{V(r,\theta) = \tilde V + \sum_{n=1}^{+\infty} a_n\, r^{n\pi/\varphi}\sin\frac{n\pi\theta}{\varphi}}$$

### Q8
#### Solution
Au voisinage du sommet, le terme $n=1$ est prépondérant si $a=a_1\ne 0$ : $V \approx \tilde V + a\,r^{\pi/\varphi}\sin\frac{\pi\theta}{\varphi}$. Le champ $\vec E = -\overrightarrow{\mathrm{grad}}\,V$ a pour composantes polaires :

$$E_r = -\frac{\partial V}{\partial r} = -a\frac{\pi}{\varphi}\,r^{\pi/\varphi-1}\sin\frac{\pi\theta}{\varphi}$$

$$E_\theta = -\frac{1}{r}\frac{\partial V}{\partial\theta} = -a\frac{\pi}{\varphi}\,r^{\pi/\varphi-1}\cos\frac{\pi\theta}{\varphi}$$

D'où le module :

$$\boxed{|\vec E(M)| = \frac{\pi|a|}{\varphi}\, r^{\pi/\varphi - 1}}$$

Le champ peut devenir très important quand $M \to O$ si l'exposant est strictement négatif :

$$\frac{\pi}{\varphi} - 1 < 0$$

$$\boxed{\varphi > \pi}$$

L'air occupe alors un angle rentrant. L'angle du conducteur, $2\pi-\varphi$, est inférieur à $\pi$. Cette arête saillante concentre le champ électrique, c'est l'**effet de pointe**.

## Partie II — Propriétés mécaniques des fils d'araignée

### Q9
#### Solution
Loi de Hooke : $\dfrac{\Delta\ell}{\ell_0} = \dfrac{F}{ES_0}$, donc $F = \dfrac{ES_0}{\ell_0}\,\Delta\ell$. L'allongement relatif étant sans dimension, $[E]=[F]/[S_0]$.

$$\boxed{[E] = \mathsf{M}\mathsf{L}^{-1}\mathsf{T}^{-2}}$$

Le module de Young a la dimension d'une pression. Il s'exprime en pascals ($1\ \text{Pa}=1\ \text{N}\cdot\text{m}^{-2}$).

Le fil se comporte comme un ressort de constante de raideur :

$$\boxed{k = \frac{ES_0}{\ell_0}}$$

### Q10
#### Solution
Géométrie du V : chaque moitié du fil a pour longueur $\ell = \sqrt{(\ell_0/2)^2 + h^2}$, l'allongement total vaut $\Delta\ell = 2\ell - \ell_0$, et la tension (loi de Hooke) vaut $T = ES_0\,\Delta\ell/\ell_0$.

L'équilibre du point $C$ (masse $m$) s'écrit $2T\sin\beta = mg$ où $\beta$ est l'angle de chaque segment avec l'horizontale, donc $\sin\beta=h/\ell$.

Pour $m$ faible, $h \ll \ell_0$ : $\ell \approx \dfrac{\ell_0}{2} + \dfrac{h^2}{\ell_0}$, donc $\Delta\ell \approx \dfrac{2h^2}{\ell_0}$ et $\sin\beta \approx \dfrac{2h}{\ell_0}$. La tension vaut alors :

$$T \approx \frac{2ES_0h^2}{\ell_0^2}$$

et l'équilibre vertical donne :

$$2T\cdot\frac{2h}{\ell_0} \approx mg$$

$$8ES_0\frac{h^3}{\ell_0^3} \approx mg$$

$$\boxed{h \approx \left(\frac{mg\ell_0^3}{8ES_0}\right)^{1/3}}$$

**Loi de puissance** : $h \propto m^{1/3}$.

### Q11
#### Solution
Avec $k=ES_0/\ell_0$ (Q9), la loi de Q10 s'écrit $h^3 \approx mg\ell_0^2/(8k)$. Pour lire la figure 5, on pose $m_0=1\ \text{mg}$ et $h_0=1\ \text{cm}$. En coordonnées $x=\ln(m/m_0)$ et $y=\ln(h/h_0)$, on attend une droite

$$y \approx \frac{x}{3}+b,$$

$$b=\frac{1}{3}\ln\left(\frac{m_0g\ell_0^2}{8kh_0^3}\right).$$

Les points sont alignés. On lit environ $(0\,;\,-0{,}31)$ et $(3\,;\,0{,}68)$ aux extrémités de la droite. La pente mesurée vaut

$$\frac{0{,}68-(-0{,}31)}{3-0}\approx 0{,}33.$$

Elle est **compatible avec la pente $1/3$** prévue. À l'origine, $3b\approx -0{,}93$. La figure 9 donne donc $e^{3b}\approx 0{,}39$. On en déduit, avec $\ell_0=5\ \text{cm}$ et $a=5\ \mu\text{m}$,

$$\boxed{k \approx \frac{m_0g\ell_0^2}{8h_0^3 e^{3b}} \approx 8\times10^{-3}\ \text{N}\cdot\text{m}^{-1}}$$

$$\boxed{E=\frac{k\ell_0}{\pi a^2}\approx 5\times10^6\ \text{Pa}=5\ \text{MPa}.}$$

### Q12
#### Solution
On note $k$ la raideur équivalente de la toile ramenée à un seul ressort et $\Delta\ell$ l'écart initial à l'équilibre. Si l'on distingue les deux ressorts identiques de la figure 6, chacun de raideur $k_0$, leurs forces de rappel s'ajoutent et $k=2k_0$.

La force de rappel est maximale au lâcher. La vitesse est maximale au passage à l'équilibre, où toute l'énergie élastique est devenue cinétique. Ainsi

$$k\Delta\ell=ma_{\max},$$

$$\frac12 k(\Delta\ell)^2=\frac12 mv_{\max}^2.$$

Avec $m=7$ mg, $v_{\max}=3$ m/s et $a_{\max}=800$ m/s², on obtient

$$\boxed{\Delta\ell=\frac{v_{\max}^2}{a_{\max}}\approx 1\ \text{cm}}$$

$$\boxed{k=\frac{ma_{\max}^2}{v_{\max}^2}\approx 0{,}5\ \text{N/m}.}$$

Dans la représentation à deux ressorts, chacun a donc pour raideur $k_0=ma_{\max}^2/(2v_{\max}^2)$.

Pendant le retour à l'équilibre, l'écart $x$ vérifie $m\ddot x=-kx$ avec $x(0)=\Delta\ell$ et $\dot x(0)=0$.

En posant $\omega=\sqrt{k/m}$, on a $x(t)=\Delta\ell\cos(\omega t)$ et $\dot x(t)=-v_{\max}\sin(\omega t)$. La puissance reçue par l'araignée vaut

$$P(t)=-kx\dot x=\frac{ma_{\max}v_{\max}}{2}\sin(2\omega t).$$

Le maximum est atteint pour $\omega t=\pi/4$, avant le passage à l'équilibre.

$$\boxed{P_{\max}=\frac{ma_{\max}v_{\max}}{2}\approx 8\ \text{mW}}$$

Avec la puissance massique musculaire $\mathcal P=326\ \text{W}\cdot\text{kg}^{-1}$, la masse minimale de muscle nécessaire pour fournir directement cette puissance serait

$$m_{\text{muscle}}=\frac{P_{\max}}{\mathcal P}\approx \frac{8{,}4\times10^{-3}}{326}\ \text{kg}.$$

$$\boxed{m_{\text{muscle}}\approx 3\times10^{-5}\ \text{kg}=30\ \text{mg}.}$$

Il faudrait près de quatre fois la masse totale de l'araignée. **Les muscles seuls ne peuvent pas fournir cette puissance instantanée.** La toile stocke l'énergie du travail musculaire pendant la mise en tension et la restitue en un temps très court.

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

$$\boxed{T_{\max} = 3mg = 2250\ \text{N} \approx 2\times10^{3}\ \text{N}}$$

### Q14
#### Solution
$N$ ressorts identiques de raideur $k$ en parallèle subissent le même allongement et leurs forces s'ajoutent :

$$\boxed{k_{\text{eq}} = Nk}$$

Les filaments se partagent la charge à parts égales. La déformation relative de chacun, de section $S=\pi a^2$, ne doit pas dépasser 1 %. D'après la loi de Hooke,

$$\frac{T_{\max}}{NE\pi a^2}\leq 0{,}01.$$

Avec $E=10\ \text{MPa}=10^7\ \text{Pa}$ et $a=5\ \mu\text{m}$, on conserve la valeur non arrondie $T_{\max}=2250\ \text{N}$ de Q13.

$$N\geq\frac{T_{\max}}{0{,}01\,E\pi a^2}\approx 2{,}86\times10^8.$$

Le plus petit entier satisfaisant cette inégalité est donc, à un chiffre significatif,

$$\boxed{N_{\min}\approx 3\times10^8\ \text{filaments}.}$$

Même sans espace entre les filaments, la section d'un faisceau circulaire doit atteindre $N_{\min}\pi a^2$. Le diamètre minimal correspondant vaut

$$\boxed{d_{\min}=2a\sqrt{N_{\min}}\approx 0{,}17\ \text{m}\approx 0{,}2\ \text{m}.}$$

**Ce diamètre est incompatible avec les films.** Même en négligeant les interstices, le diamètre requis dépasse d'un facteur voisin de 17 le centimètre annoncé.

## Partie III — Produire de la musique avec des fils d'araignée

### Q15
#### Solution
Par définition de l'angle $\alpha(x,t)$ que fait le fil avec l'horizontale :

$$ds = \sqrt{dx^2 + dz^2} = dx\sqrt{1+\left(\frac{\partial z}{\partial x}\right)^2}$$

$$\cos\alpha = \frac{dx}{ds} = \frac{1}{\sqrt{1+(\partial z/\partial x)^2}}$$

$$\sin\alpha = \frac{dz}{ds} = \frac{\partial z/\partial x}{\sqrt{1+(\partial z/\partial x)^2}}$$

À l'ordre 1 en faible pente ($|\partial z/\partial x| \ll 1$) : $ds \approx dx$, $\cos\alpha \approx 1$, $\sin\alpha \approx \dfrac{\partial z}{\partial x}$.

Théorème de la résultante cinétique appliqué à la portion $[x, x+dx]$, de masse $\mu\,dx$, en projection sur $\hat e_x$ (l'accélération longitudinale est nulle car le mouvement est purement transverse) :

$$T_x(x+dx,t) - T_x(x,t) = 0$$

$$\boxed{\frac{\partial T_x}{\partial x} = 0\ \Rightarrow\ T_x(x,t)\ \text{indépendant de } x}$$

Comme $T_z = T\sin\alpha$ est du premier ordre en la pente, on a $T = \sqrt{T_x^2 + T_z^2} \approx T_x$.

Ainsi, à chaque instant, la norme $T$ est **uniforme le long du fil** au premier ordre. Comme les extrémités sont fixes et que $ds-dx$ est du deuxième ordre en la pente, la longueur du fil ne varie pas au premier ordre. On conserve donc pour $T$ la tension élastique d'équilibre, constante dans le temps.

### Q16
#### Solution
Projection du théorème de la résultante cinétique (TRC) sur $\hat e_z$, avec $T_z \approx T\,\dfrac{\partial z}{\partial x}$ :

$$T_z(x+dx,t) - T_z(x,t) = \mu\,dx\,\frac{\partial^2 z}{\partial t^2}$$

$$\frac{\partial}{\partial x}\left(T\frac{\partial z}{\partial x}\right) = \mu\frac{\partial^2 z}{\partial t^2}$$

$T$ étant uniforme (Q15) :

$$\boxed{\frac{\partial^2 z}{\partial t^2} = c^2\frac{\partial^2 z}{\partial x^2}}$$

$$\boxed{c = \sqrt{\frac{T}{\mu}}}$$

$c$ est la **célérité des ondes transverses** le long du fil.

### Q17
#### Solution
Pour $z(x,t) = f(x-ct) + g(x+ct)$, en notant $u = x-ct$ et $v = x+ct$ :

$$\frac{\partial^2 z}{\partial t^2} = c^2 f''(u) + c^2 g''(v)$$

$$\frac{\partial^2 z}{\partial x^2} = f''(u) + g''(v)$$

L'équation de d'Alembert est bien vérifiée. **Interprétation** : $f(x-ct)$ est une onde progressive se propageant vers les $x$ croissants à la vitesse $c$ ; $g(x+ct)$ se propage vers les $x$ décroissants.

### Q18
#### Solution
Les extrémités du fil sont fixes, donc $\underline z(0,t)=\underline z(\ell,t)=0$ à tout instant. Pour

$$\underline z(x,t)=\underline A e^{j(\omega t-kx)}+\underline B e^{j(\omega t+kx)},$$

la première condition impose $\underline A+\underline B=0$, soit

$$\boxed{\underline B=-\underline A}.$$

En $x=\ell$, il vient $\underline A(e^{-jk\ell}-e^{jk\ell})=-2j\underline A\sin(k\ell)=0$. Pour un mode non nul, il faut $\sin(k\ell)=0$ et $k\ne 0$. On obtient

$$\boxed{k_p=\frac{p\pi}{\ell},\quad p\in\mathbb N^*}.$$

La substitution dans l'équation de Q16 donne $\omega^2=c^2k^2$. Pour les pulsations positives,

$$\boxed{\omega_p=ck_p=\frac{p\pi c}{\ell}}.$$

Ce sont des **ondes stationnaires**. Les deux ondes de même amplitude se propagent en sens opposés et leur somme $\underline z(x,t)=-2j\underline A\sin(k_px)e^{j\omega_p t}$ possède des nœuds fixes aux zéros du sinus.

### Q19
#### Solution
La note fondamentale correspond au mode $p = 1$ : $f_1 = \dfrac{\omega_1}{2\pi} = \dfrac{c}{2\ell} = \dfrac{1}{2\ell}\sqrt{\dfrac{T}{\mu}}$.

Avec $\ell=\frac{1}{3}\ \text{m}$, $f_1=300\ \text{Hz}$ et $\mu=0{,}5\ \text{mg/m}=5\times10^{-7}\ \text{kg/m}$, on trouve $c=2\ell f_1=200\ \text{m/s}$.

$$T=4\ell^2f_1^2\mu=5\times10^{-7}\times 200^2\ \text{N}.$$

$$\boxed{T=2\times10^{-2}\ \text{N}\ll T_e\approx 10\ \text{N}}$$

**La note de 300 Hz est donc accessible dans le régime élastique** de la corde.

### Q20
#### Solution
On injecte la forme $\underline z = e^{j(\omega t - kx)}$ dans l'équation (2), $\mu\dfrac{\partial^2 z}{\partial t^2} - T\dfrac{\partial^2 z}{\partial x^2} + \dfrac{E\pi a^4}{4}\dfrac{\partial^4 z}{\partial x^4} = 0$ :

$$-\mu\omega^2 + Tk^2 + \frac{E\pi a^4}{4}k^4 = 0$$

$$\boxed{\omega^2 = \frac{T}{\mu}k^2 + \frac{E\pi a^4}{4\mu}k^4}$$

Pour obtenir $k$ en fonction de $\omega$, posons $D=E\pi a^4/4$ et $X=k^2$. L'équation $DX^2+TX-\mu\omega^2=0$ a une seule racine positive pour $\omega>0$. Le nombre d'onde du mode propagatif est donc

$$\boxed{k(\omega)=\sqrt{\frac{\sqrt{T^2+4D\mu\omega^2}-T}{2D}}}.$$

Avec la même forme sinusoïdale qu'en Q18, les extrémités fixes imposent toujours $k_n=n\pi/\ell$. En posant $\omega_n=2\pi f_n$, on obtient

$$(2\pi f_n)^2 = \frac{T}{\mu}\frac{n^2\pi^2}{\ell^2}\left(1 + \frac{E\pi a^4}{4T}\frac{n^2\pi^2}{\ell^2}\right)$$

$$\boxed{f_n = \frac{nc}{2\ell}\sqrt{1 + Bn^2}}$$

$$\boxed{B = \frac{\pi^3 E a^4}{4T\ell^2}}$$

Le coefficient $B$ est constant pour une corde et une tension données. C'est $Bn^2$ qui croît avec le rang $n$. Pour $n>1$, le rapport

$$\frac{f_n}{nf_1}=\sqrt{\frac{1+Bn^2}{1+B}}=\sqrt{1+(n^2-1)\frac{B}{1+B}}$$

est supérieur à 1 et croît avec $B$. Le partiel de rang $n$ est donc plus aigu que l'harmonique $nf_1$.

**Comparaison à tension et longueur fixées.** La soie d'araignée a pour paramètres $E=6{,}0$ GPa et $a=350\ \mu$m, la corde classique $E=2{,}5$ GPa et $a=400\ \mu$m. Comme $B$ est proportionnel à $Ea^4$, on obtient

$$\frac{B_{\text{araignée}}}{B_{\text{classique}}} = \frac{6{,}0}{2{,}5}\times\left(\frac{350}{400}\right)^4 \approx 2{,}4\times 0{,}59 \approx 1{,}4$$

**La corde en soie présente une inharmonicité plus marquée.** Son coefficient $B$ est environ 40 % plus élevé. Les fréquences absolues dépendent aussi de la masse linéique $\mu$. Les pics intenses à haute fréquence sont une observation rapportée dans l'énoncé. La relation de dispersion donne les fréquences des modes, sans en prédire les amplitudes.

## Bilan

- **Partie I (électrostatique)** — Pour $d=4$ mm, $m_g\approx 3\times10^{-5}$ kg. Au sol, $\sigma=-\varepsilon_0E_0\approx -1$ nC/m². Le modèle uniforme prédit environ 7 MV, soit 20 fois la tension mesurée.
  - Éventail de $2n$ charges, $p=8$, $G(n)=1+2\sum_{k=1}^{n-1}1/\sin(\pi k/(2n))$. Sans champ extérieur, $U=nq^2G(n)/(8\pi\varepsilon_0L\sin\alpha)$, équilibre plat $\alpha=\pi/2$ et période $T=2\pi\sqrt{4\pi\varepsilon_0mL^3/(q^2G(n))}$.
  - Dans le champ terrestre, $\tan\alpha\sin^2\alpha=|q|G(n)/(16\pi\varepsilon_0E_0L^2)$. On obtient $q\approx -1$ nC pour $\alpha=30^\circ$, $2n=6$ et $L=1$ m.
  - Au sol, la force par fil est de l'ordre de $10^{-7}$ N. Le poids des plus petites araignées, $m_g g\approx 4\times10^{-5}$ N, demanderait quelques centaines de fils en l'absence d'autres forces ou d'effet de pointe.
  - Au voisinage du coin, $V=\tilde V+\sum_{n\ge1} a_n r^{n\pi/\varphi}\sin(n\pi\theta/\varphi)$. Si $a_1\ne0$, $|\vec E|\propto r^{\pi/\varphi-1}$ diverge pour $\varphi>\pi$ (angle rentrant dans l'air).
- **Partie II (mécanique du fil)** — $E$ s'exprime en Pa et $k=ES_0/\ell_0$. Pour le fil en V, $h\approx (mg\ell_0^3/(8ES_0))^{1/3}$. La pente mesurée est compatible avec $1/3$, et l'ordonnée à l'origine donne $k\approx 8\times10^{-3}$ N/m et $E\approx 5$ MPa.
  - Araignée catapulte, $\Delta\ell=v_{\max}^2/a_{\max}\approx 1$ cm, $k\approx 0{,}5$ N/m, $P_{\max}=ma_{\max}v_{\max}/2\approx 8$ mW. Les 30 mg de muscle requis dépassent la masse de l'araignée.
  - Spiderman, $T_{\max}=3mg=2250$ N. Avec $E=10$ MPa, $N_{\min}\approx 3\times10^8$ filaments et $d_{\min}\approx 0{,}2$ m, bien au-delà du centimètre.
- **Partie III (ondes)** — Pour un fil tendu, $T$ uniforme, l'équation de d'Alembert a pour célérité $c=\sqrt{T/\mu}$ et pour solutions $f(x-ct)+g(x+ct)$. Les modes stationnaires vérifient $k_p=p\pi/\ell$ et $\omega_p=p\pi c/\ell$.
  - À 300 Hz, avec $\ell=\frac{1}{3}$ m et $\mu=0{,}5$ mg/m, la tension $T=2\times10^{-2}$ N est très inférieure à la limite élastique de 10 N.
  - Corde raide, $\omega^2=(T/\mu)k^2+(E\pi a^4/(4\mu))k^4$ et $f_n=\frac{nc}{2\ell}\sqrt{1+Bn^2}$ avec $B=\pi^3Ea^4/(4T\ell^2)$. Le rapport $B_{\text{araignée}}/B_{\text{classique}}\approx 1{,}4$ indique une inharmonicité plus marquée pour la soie.
- **Méthodes à retenir** : théorème de Gauss au sol ; sommation discrète de potentiels avec regroupement par symétrie ; conservation de l'énergie pour les petites oscillations ; loi de Hooke + géométrie pour la loi de puissance ; conservation de l'énergie pour le pendule ; TRC sur un élément de fil pour d'Alembert ; injection d'onde plane pour la dispersion.
