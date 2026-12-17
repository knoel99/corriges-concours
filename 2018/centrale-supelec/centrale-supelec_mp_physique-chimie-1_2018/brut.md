# Centrale-Supélec MP — Physique-chimie 1 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Physique-chimie 1 du concours Centrale-Supélec, filière MP, session 2018 (4 h, calculatrices autorisées). Le sujet porte sur la **couronne solaire** et s'articule en **cinq parties et 65 questions** :

- **Partie I — Température dans la couronne solaire** (Q1–Q19) : modèle d'atmosphère isotherme en champ de pesanteur (uniforme puis sphérique), loi de Boltzmann, hauteur d'échelle ; ionisation du fer (FeXIV) et énergie de photon ; énergie cinétique moyenne et chocs ; élargissement Doppler thermique des raies ;
- **Partie II — Densité volumique d'électrons dans la couronne** (Q20–Q28) : onde plane progressive harmonique dans le vide, vecteur de Poynting, intensité ; diffusion Thomson par un électron (section efficace) ; contenu électronique d'une colonne coronale et densité moyenne ;
- **Partie III — Rayonnement radio de la couronne** (Q29–Q39) : propagation dans un plasma (conductivité complexe, pulsation plasma, relation de dispersion) ; oscillations plasma (équations couplées, pulsation plasma) ; sursaut radio de type III et vitesse des particules excitatrices ;
- **Partie IV — Prolongement de la couronne dans l'espace interplanétaire** (Q40–Q48) : conduction thermique à $\lambda \propto T^{5/2}$, profil de température, mission Parker Solar Probe (loi de Kepler, ellipse, vitesse au périhélie, durée passée à $r\leq 10R_s$) ;
- **Partie V — Correction de trajectoire** (Q49–Q65) : propulseur à hydrazine (décomposition catalytique, bilan enthalpique, ΔT adiabatique monobare) ; synthèse Raschig (cinétique, ordre, constante de vitesse, énergie d'activation, temps de demi-réaction, catalyse par HO⁻) ; titrage spectrophotométrique de l'hydrazine (loi de Beer-Lambert, dilutions, teneur massique).

## Partie I — Température dans la couronne solaire

**I.A — Une atmosphère très étendue**

### Q1
#### Solution
L'énergie potentielle d'une particule de masse $m$ à l'altitude $z$ (origine en $z = 0$) vaut :

$$\boxed{E_p(z) = m g_s z}$$

La statistique de Boltzmann donne $n_1(z) = n_0 \exp\left(-\dfrac{E_p(z)}{k_B T}\right)$, soit :

$$n_1(z) = n_0 \exp\left(-\frac{m g_s z}{k_B T}\right) = n_0 e^{-z/H}$$

avec la hauteur d'échelle :

$$\boxed{H = \frac{k_B T}{m g_s}}$$

### Q2
#### Solution
Le milieu, localement neutre, est constitué d'hydrogène totalement ionisé : chaque atome d'hydrogène fournit un proton (masse $m_p$) et un électron (masse $m_e$), en nombres égaux. La masse moyenne par particule est donc :

$$\boxed{m = \frac{m_p + m_e}{2} \approx \frac{m_p}{2} \approx 8{,}37 \times 10^{-28}\ \text{kg}}$$

### Q3
#### Solution
On a $n_1(z_2)/n_1(z_1) = \exp(-z_2/H) = 10^{-3}$ avec $z_2 = R_s$, d'où :

$$H = \frac{R_s}{\ln(10^3)} = \frac{6{,}96 \times 10^8}{6{,}908} \approx 1{,}01 \times 10^8\ \text{m}$$

$$\boxed{H \approx 1{,}0 \times 10^8\ \text{m}}$$

La température s'en déduit par $T = m g_s H / k_B$ :

$$\boxed{T \approx \frac{8{,}37 \times 10^{-28} \times 274 \times 1{,}01 \times 10^8}{1{,}381 \times 10^{-23}} \approx 1{,}7 \times 10^6\ \text{K}}$$

### Q4
#### Solution
Pour $r \geq R_s$, en négligeant la masse de la couronne et avec une distribution de masse solaire à symétrie sphérique, le théorème de Gauss (équivalent de la loi de Newton pour les coquilles) donne :

$$\boxed{g(r) = \frac{\mathcal{G} M_s}{r^2} = g_s \left(\frac{R_s}{r}\right)^2}$$

### Q5
#### Solution
Le plasma est un gaz parfait isotherme : $p = n k_B T$, et sa masse volumique est $\rho = m n$. L'équilibre hydrostatique $dp/dr = -\rho(r) g(r)$ s'écrit :

$$k_B T \frac{dn}{dr} = -m n\, g_s \frac{R_s^2}{r^2}$$

soit $dn/n = -(m g_s R_s^2 / k_B T)\, dr/r^2$. En intégrant de $R_s$ à $r$ :

$$\ln\frac{n_2(r)}{n'_0} = \frac{m g_s R_s^2}{k_B T}\left(\frac{1}{r} - \frac{1}{R_s}\right) = -\frac{R_s}{H}\left(1 - \frac{R_s}{r}\right)$$

$$\boxed{n_2(r) = n'_0 \exp\left[-\frac{R_s}{H}\left(1 - \frac{R_s}{r}\right)\right]}$$

### Q6
#### Solution
Le plasma d'hydrogène vérifie $n_e = n_2/2$. D'après Q5, pour $x=R_s/r$, la grandeur $y=\ln(n_e/n_{\mathrm{ref}})$ est affine en $x$, de pente $R_s/H$. On prend $n_{\mathrm{ref}}=10^{13}\ \mathrm{m}^{-3}$.

Les deux points extrêmes du tableau 1 donnent

$$\frac{R_s}{H}\approx\frac{\ln(35/3)}{1/1{,}1-1/1{,}5}\approx 10{,}1.$$

Sur les cinq points, la régression linéaire donne $y\simeq 10{,}38x-5{,}79$ avec un coefficient de détermination $R^2\simeq 0{,}993$. Le modèle décrit donc bien la décroissance sur l'intervalle étudié. La pente ajustée donne $H\simeq 6{,}71\times10^7\ \mathrm{m}$, d'où

$$\boxed{T = \frac{m g_s H}{k_B} \approx \frac{8{,}37 \times 10^{-28} \times 274 \times 6{,}71 \times 10^7}{1{,}381 \times 10^{-23}} \approx 1{,}1 \times 10^6\ \text{K}}$$

soit une température de l'ordre de $10^6$ K, cohérente avec la partie I.B.

**I.B — Présence de fer hautement ionisé**

### Q7
#### Solution
Un photon incident peut ioniser FeXIII en FeXIV si son énergie atteint ou dépasse $E_1 = 355$ eV :

$$\frac{hc}{\lambda} \geq E_1$$

Il faut donc $\lambda\leq\lambda_{\max}$, avec

$$\boxed{\lambda_{\max}=\frac{hc}{E_1}\simeq 3{,}5\ \mathrm{nm}}$$

Le seuil se situe dans le domaine des **rayons X mous**.

### Q8
#### Solution
Par le théorème de l'équipartition (3 degrés de liberté de translation) :

$$\boxed{\langle E_c \rangle = \frac{3}{2} k_B T}$$

### Q9
#### Solution
Selon le critère proposé, l'ionisation est probable si la somme des énergies cinétiques moyennes de l'électron et de l'ion FeXIII dépasse $E_1$ :

$$\frac{3}{2} k_B T + \frac{3}{2} k_B T > E_1$$

$$\boxed{T > \frac{355 \times 1{,}602 \times 10^{-19}}{3 \times 1{,}381 \times 10^{-23}} \approx 1{,}4 \times 10^6\ \text{K}}$$

La température de la couronne est donc de l'ordre de **$10^6$ K**.

### Q10
#### Solution
On estime la température des régions les plus émissives par celle où la fraction massique de l'ion est maximale. On lit sur la figure 3 l'abscisse $\log_{10}(T/\mathrm{K})$ de chaque maximum, puis on identifie les images grâce à la légende de la figure 4.

- À droite, à $19{,}5\ \mathrm{nm}$, le maximum de FeXII se situe vers $6{,}20$.

$$\boxed{T_{\mathrm{FeXII}}\simeq 10^{6{,}20}\ \mathrm{K}\simeq 1{,}6\times10^6\ \mathrm{K}}$$

- À gauche, à $28{,}4\ \mathrm{nm}$, le maximum de FeXV se situe vers $6{,}35$.

$$\boxed{T_{\mathrm{FeXV}}\simeq 10^{6{,}35}\ \mathrm{K}\simeq 2{,}2\times10^6\ \mathrm{K}}$$

### Q11
#### Solution
Chaque état d'ionisation du fer n'existe de manière abondante que dans une **plage de température étroite** (figure 3) : chaque raie émise par un ion donné est donc un **thermomètre** de la région où cet ion domine. Observer des raies de plusieurs états d'ionisation permet de **cartographier la structure thermique de la couronne** (par exemple des régions actives plus chaudes que la couronne calme).

### Q12
#### Solution
À $10^6\ \mathrm{K}$, $k_BT\simeq 86\ \mathrm{eV}$ dépasse largement l'énergie d'ionisation de l'hydrogène ($13{,}6\ \mathrm{eV}$). L'hydrogène est presque entièrement ionisé. Les protons, dépourvus d'électron lié, ne produisent pas de raies de transition électronique.

Le fer ($Z=26$) conserve des électrons liés même après treize ionisations. Les chocs électroniques peuvent exciter ces ions, dont la désexcitation produit des raies visibles malgré la faible abondance du fer. Par exemple, l'énergie du photon de la raie verte vaut $hc/(530{,}3\ \mathrm{nm})\simeq 2{,}34\ \mathrm{eV}$.

**I.C — Des raies d'émission très larges**

### Q13
#### Solution
L'effet décrit est l'**effet Doppler thermique** : le mouvement aléatoire des ions émetteurs élargit la raie autour de $\nu_0$ (élargissement Doppler thermique).

### Q14
#### Solution
La relation Doppler $\nu \approx (1 - (\vec{v}\cdot\vec{u})/c)\nu_0$ donne $\nu - \nu_0 = -(\nu_0/c)(\vec{v}\cdot\vec{u})$. En élevant au carré puis en moyennant sur les ions, on obtient

$$\boxed{\Delta\nu = \sqrt{\langle(\nu - \nu_0)^2\rangle_i} = \frac{\nu_0}{c} \sqrt{\langle(\vec{v}\cdot\vec{u})^2\rangle_i}}$$

### Q15
#### Solution
Par équipartition de l'énergie cinétique sur les 3 degrés de liberté :

$$\frac{1}{2} m_{Fe} \langle v^2 \rangle_i = \frac{3}{2} k_B T$$

$$\boxed{\langle v^2 \rangle_i = \frac{3 k_B T}{m_{Fe}}}$$

### Q16
#### Solution
La distribution des vitesses étant isotrope, les trois composantes de $\vec{v}$ jouent le même rôle, donc $\langle v_x^2\rangle = \langle v_y^2\rangle = \langle v_z^2\rangle = \langle v^2\rangle/3$. La projection sur toute direction fixe $\vec{u}$ donne :

$$\boxed{\langle(\vec{v}\cdot\vec{u})^2\rangle_i = \frac{\langle v^2\rangle_i}{3}}$$

### Q17
#### Solution
En combinant Q14, Q15 et Q16 :

$$\boxed{\Delta\nu = \frac{\nu_0}{c}\sqrt{\frac{k_B T}{m_{Fe}}}}$$

Pour la longueur d'onde, avec $\lambda = c/\nu$ et $\Delta\nu \ll \nu_0$ :

$$\Delta\lambda = \frac{c}{\nu_0^2}\Delta\nu = \frac{\lambda_0^2}{c}\Delta\nu$$

$$\boxed{\Delta\lambda = \lambda_0 \sqrt{\frac{k_B T}{m_{Fe} c^2}}}$$

### Q18
#### Solution
Avec $m_{Fe} = M_{Fe}/\mathcal{N}_A = \dfrac{55{,}8 \times 10^{-3}}{6{,}02 \times 10^{23}} \approx 9{,}27 \times 10^{-26}$ kg, $\lambda_0 = 530{,}3$ nm et $\Delta\lambda = 0{,}03$ nm :

$$T = \frac{m_{Fe} c^2}{k_B}\left(\frac{\Delta\lambda}{\lambda_0}\right)^2$$

$$\boxed{T \approx \frac{9{,}27 \times 10^{-26} \times (2{,}998 \times 10^8)^2}{1{,}381 \times 10^{-23}} \times \left(\frac{0{,}03}{530{,}3}\right)^2 \approx 1{,}9 \times 10^6\ \text{K}}$$

### Q19
#### Solution
La valeur non arrondie de Q18 donne $\log_{10}(T/\mathrm{K})\simeq 6{,}29$. Le maximum de la courbe de FeXIV se situe vers $6{,}30$ sur la figure 3. La température déduite de la largeur de la raie verte est donc **cohérente** avec celle où FeXIV est le plus abondant.

## Partie II — Densité volumique d'électrons dans la couronne solaire

**II.A — Intensité d'une onde plane progressive harmonique**

### Q20
#### Solution
Quelle que soit la polarisation, les champs $\vec E$ et $\vec B$ sont **transverses** (orthogonaux à $\vec u_z$) et orthogonaux entre eux. Ils vérifient à chaque instant

$$\boxed{\vec B = \frac{\vec u_z \wedge \vec E}{c}}$$

Ainsi $E=cB$ et les deux champs sont en phase. La relation de dispersion est **linéaire**

$$\boxed{\omega = c k}$$

(le milieu est assimilé au vide, non dispersif, d'indice $n = 1$).

### Q21
#### Solution
Le vecteur de Poynting vaut $\vec{\Pi} = \vec{E} \wedge \vec{B}/\mu_0$. Avec $B = E/c$ et $\vec{u}_z \wedge \vec{E} = c\vec{B}$ :

$$\boxed{\vec{\Pi} = \frac{E^2}{\mu_0 c}\vec{u}_z = \varepsilon_0 c E^2\, \vec{u}_z}$$

### Q22
#### Solution
D'après Q21, l'intensité vaut

$$\boxed{I = \langle \vec{\Pi}\cdot\vec u_z\rangle = \varepsilon_0 c \langle E^2\rangle}$$

Pour une onde harmonique, chaque composante a pour carré moyen la moitié du carré de son amplitude. En posant $E_0^2=E_{0x}^2+E_{0y}^2$, on a donc

$$\boxed{I = \frac{1}{2}\varepsilon_0 c E_0^2}$$

**II.B — Diffusion par les électrons de la couronne K**

### Q23
#### Solution
La force magnétique a une norme au plus égale à $evB$. Comme $B=E/c$, elle est négligeable devant $eE$ si **$v\ll c$**.

Pour un électron de la couronne à $T\sim10^6\ \mathrm K$, l'équipartition donne une vitesse quadratique moyenne

$$v_{\mathrm{th}}=\sqrt{\frac{3k_BT}{m_e}}\simeq 6{,}7\times10^6\ \mathrm{m\,s^{-1}}\simeq 0{,}022\,c.$$

La condition est donc satisfaite pour les vitesses thermiques typiques, en supposant que l'onde ne perturbe que faiblement le mouvement.

### Q24
#### Solution
La phase de l'onde dépend de la position par $-kz$. Pendant une période $\mathcal T=2\pi/\omega=\lambda/c$, le déplacement longitudinal doit donc vérifier $k|\Delta z|\ll1$.

Avec $|v_z|$ de l'ordre de $\sqrt{k_BT/m_e}$ par équipartition, à $10^6\ \mathrm K$ on trouve

$$k|\Delta z|\simeq k|v_z|\mathcal T=\frac{2\pi|v_z|}{c}\sim 0{,}08.$$

On peut donc négliger la variation spatiale du champ sur une période et conserver sa seule dépendance harmonique en temps.

### Q25
#### Solution
**Dimension** : $\sigma = \langle P\rangle/I$ a la dimension d'une puissance sur une puissance surfacique, soit $\text{W}/(\text{W}\cdot\text{m}^{-2}) = \text{m}^2$ : c'est bien une section.

En négligeant la force magnétique, $m_e\vec a=-e\vec E$. On a donc $\langle a^2\rangle=(e/m_e)^2\langle E^2\rangle$. La puissance donnée dans l'énoncé a pour moyenne

$$\langle P\rangle = \frac{e^4}{6\pi\varepsilon_0 c^3 m_e^2}\langle E^2\rangle.$$

En divisant par $I=\varepsilon_0 c\langle E^2\rangle$ (Q22), on obtient

$$\boxed{\sigma = \frac{e^4}{6\pi\varepsilon_0^2 m_e^2 c^4} \simeq 6{,}65\times10^{-29}\ \mathrm{m}^2}$$

Cette section efficace de diffusion Thomson, indépendante de la fréquence, vaut aussi $(8\pi/3)r_e^2$, où $r_e=e^2/(4\pi\varepsilon_0m_ec^2)\simeq 2{,}82\times10^{-15}\ \mathrm{m}$.

**II.C — Contenu électronique de la couronne**

### Q26
#### Solution
Bilan de puissance sur une tranche d'épaisseur $dz$ : la puissance diffusée par les $n_e(z) S\,dz$ électrons de la tranche est $dP = \sigma I(z) n_e(z) S\,dz$, et elle est prélevée sur le faisceau : $S\,dI = -dP$. Donc :

$$\frac{dI}{dz} = -\sigma n_e(z) I$$

En intégrant entre $0$ et $h$ et en notant $N=\int_0^h n_e(z)\,dz$, on trouve

$$\boxed{I(h) = I(0)\exp\left(-\sigma\int_0^h n_e(z)\,dz\right) = e^{-N\sigma} I(0)}$$

### Q27
#### Solution
Si $N\sigma \ll 1$, $e^{-N\sigma} \approx 1 - N\sigma$. La fraction de la puissance incidente diffusée par la colonne est $f = 1 - I(h)/I(0)$ :

$$\boxed{f \approx N\sigma}$$

### Q28
#### Solution
On assimile le trajet de la lumière à une traversée radiale de longueur $h=0{,}6R_s\simeq4{,}18\times10^8\ \mathrm m$. D'après Q27, le contenu électronique est

$$N\simeq\frac{f}{\sigma}=\frac{10^{-6}}{6{,}65\times10^{-29}}\ \mathrm{m}^{-2}\simeq1{,}50\times10^{22}\ \mathrm{m}^{-2}.$$

La moyenne le long de ce trajet vaut donc

$$\boxed{\bar{n}_e = \frac{N}{h} = \frac{1{,}50 \times 10^{22}}{4{,}18 \times 10^8} \approx 3{,}6 \times 10^{13}\ \text{m}^{-3}}$$

Cette estimation est du même ordre de grandeur que les densités de la partie haute du tableau 1.

## Partie III — Rayonnement radio de la couronne solaire

**III.A — Propagation dans un plasma**

### Q29
#### Solution
Hypothèses : plasma d'hydrogène totalement ionisé, localement neutre et dilué ; les **protons sont immobiles** ($m_p \gg m_e$) ; les électrons sont **libres** (pas de force de rappel) et en régime linéaire (petites perturbations) ; les **collisions sont négligeables** ($\omega\tau \gg 1$, où $\tau$ est le temps moyen entre collisions) ; le champ magnétique de l'onde est négligé (mouvement non relativiste). On suppose le plasma homogène à l'échelle de la longueur d'onde et les effets de pression négligeables.

L'équation du mouvement d'un électron en régime harmonique $e^{i\omega t}$ s'écrit $i m_e \omega \vec{v} = -e\vec{E}$, d'où $\vec{j} = -n_e e\vec{v}$ :

$$\boxed{\sigma(\omega) = \frac{n_e e^2}{i m_e \omega}}$$

(conductivité purement imaginaire : le courant est en quadrature arrière sur le champ).

### Q30
#### Solution
Pour une onde en $e^{i(\omega t-\vec k\cdot\vec r)}$, la neutralité locale impose $\vec k\cdot\vec E=0$ par Maxwell-Gauss. Avec $\vec j=\sigma\vec E$, Maxwell-Faraday et Maxwell-Ampère donnent respectivement

$$
\begin{aligned}
\vec k\wedge\vec E &= \omega\vec B,\\
-i\vec k\wedge\vec B &= \mu_0(\sigma+i\omega\varepsilon_0)\vec E.
\end{aligned}
$$

La transversalité entraîne $\vec k\wedge(\vec k\wedge\vec E)=-k^2\vec E$. En éliminant $\vec B$, on trouve $ik^2/\omega=\mu_0(\sigma+i\omega\varepsilon_0)$, donc

$$k^2=\frac{\omega^2}{c^2}-i\mu_0\omega\sigma.$$

En remplaçant $\sigma$ par son expression de Q29 et en posant $\omega_p^2=n_e e^2/(\varepsilon_0m_e)$, il vient

$$\boxed{k^2=\frac{\omega^2-\omega_p^2}{c^2}}$$

### Q31
#### Solution
Une onde progressive exige un nombre d'onde réel non nul, soit

$$\boxed{\omega > \omega_p}$$

Si $\omega<\omega_p$, le nombre d'onde est imaginaire pur. Dans un plasma occupant $x>0$, avec la convention $e^{i(\omega t-kx)}$, on retient $k=-i\kappa$ où $\kappa=\sqrt{\omega_p^2-\omega^2}/c>0$. L'amplitude décroît en $e^{-\kappa x}$ dans le plasma. L'onde est **évanescente**.

À la coupure $\omega=\omega_p$, $k=0$. Le champ harmonique est uniforme dans l'espace, sans propagation.

**III.B — Oscillations plasma**

### Q32
#### Solution
Les protons (densité $n_0$, charge $+e$) sont fixes ; les électrons (densité $n_e$, charge $-e$) forment la densité volumique de charge :

$$\boxed{\rho(x,t) = e\,(n_0 - n_e(x,t))}$$

### Q33
#### Solution
La conservation locale de la charge $\partial\rho/\partial t + \partial j_x/\partial x = 0$, avec $j_x = -e n_e v_e$ et $\rho = e(n_0 - n_e)$, donne $-e\,\partial n_e/\partial t - e\,\partial(n_e v_e)/\partial x = 0$ :

$$\boxed{\frac{\partial n_e}{\partial t} + \frac{\partial(n_e v_e)}{\partial x} = 0}$$

### Q34
#### Solution
Pour $\vec E=E(x,t)\vec u_x$, la divergence se réduit à $\partial E/\partial x$. L'équation scalaire de Maxwell-Gauss $\nabla\cdot\vec E=\rho/\varepsilon_0$ donne donc

$$\boxed{\frac{\partial E_x}{\partial x} = \frac{e\,(n_0 - n_e(x,t))}{\varepsilon_0}}$$

### Q35
#### Solution
Le mouvement d'un électron est régi par la relation fondamentale de la dynamique (le poids est négligeable) : $m_e\,d\vec{v}_e/dt = -e\vec{E}$, soit en approximation linéaire ($dv_e/dt \approx \partial v_e/\partial t$) :

$$\boxed{m_e \frac{\partial v_e}{\partial t} = -e E \qquad \text{(III.3)}}$$

### Q36
#### Solution
En injectant les formes complexes $n_e = n_0 + N e^{i(\omega t - kx)}$, $v_e = V e^{i(\omega t - kx)}$, $E = E_0 e^{i(\omega t - kx)}$ dans (III.1), (III.2), (III.3) :

$$i\omega N - i k n_0 V = 0$$

$$-ik E_0 = -\frac{eN}{\varepsilon_0}$$

$$i\omega m_e V = -e E_0$$

Pour une onde de densité non triviale ($N\ne0$), les deux dernières équations donnent $k\omega m_e V=e^2N/\varepsilon_0$. En remplaçant $kV$ par $\omega N/n_0$ d'après la première et en simplifiant par $N$, on obtient

$$\boxed{\omega^2 = \frac{n_0 e^2}{m_e \varepsilon_0} = \omega_p^2}$$

La pulsation est nécessairement la **pulsation plasma** $\omega_p = \sqrt{n_0 e^2/(m_e\varepsilon_0)}$ : ce sont des oscillations propres, indépendantes de $k$.

**III.C — Sursaut radio**

### Q37
#### Solution
La fréquence du rayonnement émis à la pulsation plasma vaut $f_p = \omega_p/(2\pi)$ :

$$\boxed{f_p = \frac{1}{2\pi}\sqrt{\frac{n_0 e^2}{m_e \varepsilon_0}} = \frac{1}{2\pi}\sqrt{\frac{10^{14} \times (1{,}602 \times 10^{-19})^2}{9{,}109 \times 10^{-31} \times 8{,}854 \times 10^{-12}}} \approx 9{,}0 \times 10^7\ \text{Hz} \approx 90\ \text{MHz}}$$

### Q38
#### Solution
**Trajet jusqu'à la Terre.** À l'émission, la fréquence est à la coupure locale. Vers l'extérieur de la couronne, la densité électronique décroît et la fréquence plasma, proportionnelle à $\sqrt{n_e}$, diminue. Dès que $n_e<10^{14}\ \mathrm{m}^{-3}$, les $90\ \mathrm{MHz}$ de Q37 dépassent la coupure. L'onde peut donc atteindre l'atmosphère terrestre si elle ne rencontre pas de couche plus dense sur le trajet.

**Traversée de l'atmosphère.** Pour une densité électronique maximale de l'ionosphère de l'ordre de $10^{12}\ \mathrm{m}^{-3}$, la fréquence plasma est de l'ordre de $9\ \mathrm{MHz}$. Elle est bien inférieure à $90\ \mathrm{MHz}$. L'onde peut donc aussi **atteindre le sol**.

### Q39
#### Solution
La fréquence d'émission est la fréquence plasma locale : $f^2 = K n_e$ avec $K = e^2/(4\pi^2\varepsilon_0 m_e) \approx 80{,}6$ SI. Avec $n_e(r) = N_1 e^{b R_s/r}$ ($N_1 = 4 \times 10^{10}$ m$^{-3}$, $b \approx 10$) :

$$
\begin{aligned}
2f\frac{df}{dt} &= Kv\frac{dn_e}{dr}\\
&=-v f^2\frac{bR_s}{r^2}.
\end{aligned}
$$

d'où :

$$\boxed{v = -\frac{2r^2}{f\,b R_s}\frac{df}{dt}}$$

Pour estimer la vitesse moyenne, on inverse la relation entre le rayon et la fréquence,

$$r(f)=\frac{bR_s}{\ln\!\left[f^2/(KN_1)\right]}.$$

À $120\ \mathrm{MHz}$, on obtient $r\simeq 1{,}19R_s$. À $75\ \mathrm{MHz}$, on trouve $r\simeq 1{,}34R_s$. La distance radiale parcourue en une seconde vaut donc environ $0{,}15R_s$.

$$\boxed{v \approx 1{,}0 \times 10^8\ \text{m/s} \approx \frac{c}{3}}$$

Cette vitesse radiale moyenne, de l'ordre du tiers de la vitesse de la lumière, dépasse de loin la vitesse thermique des électrons de la couronne (Q23). L'approximation $v\ll c$ devient discutable pour ces particules. Cette vitesse est compatible avec un faisceau d'électrons très énergétiques. La seule dérive de fréquence ne détermine pas la nature des particules.

## Partie IV — Prolongement de la couronne dans l'espace interplanétaire

**IV.A — Température dans la couronne solaire et dans le milieu interplanétaire**

### Q40
#### Solution
À $T = T_0$, la loi $\lambda(T) = (T/T_0)^{5/2}\lambda_0$ donne $\lambda(T_0) = \lambda_0$ :

$$\boxed{\lambda(T_0) = 9 \times 10^3\ \text{W}\cdot\text{K}^{-1}\cdot\text{m}^{-1}}$$

Un bon conducteur thermique terrestre, le cuivre, a $\lambda_{Cu} \approx 400$ W·K⁻¹·m⁻¹ : le plasma coronal conduit environ **20 fois mieux que le cuivre**, c'est un excellent conducteur thermique.

### Q41
#### Solution
C'est la **loi de Fourier** de la conduction thermique :

$$\boxed{\vec{j}_t = -\lambda(T)\,\overrightarrow{\nabla} T}$$

### Q42
#### Solution
En régime permanent sans source, la puissance thermique $4\pi r^2 j_r$ traversant une sphère centrée sur le Soleil est indépendante de son rayon. La loi de Fourier donne $j_r=-\lambda(T)\,dT/dr$, donc, pour une constante $C$,

$$r^2\lambda(T)\frac{dT}{dr}=-C.$$

Avec $\lambda(T) = \lambda_0 (T/T_0)^{5/2}$ et en posant $u = (T/T_0)^{7/2}$ (de sorte que $du/dr = (7/2)(T/T_0)^{5/2}(1/T_0)\,dT/dr$) :

$$r^2\frac{du}{dr}=-\frac{7C}{2\lambda_0 T_0}$$

Ainsi $u$ est affine en $1/r$. La condition $T(r_0)=T_0$ donne finalement

$$\boxed{T(r) = T_0\left[1 - K\left(\frac{1}{r_0} - \frac{1}{r}\right)\right]^{2/7}}$$

La constante $K$ est homogène à une longueur.

### Q43
#### Solution
On néglige $T(\infty)$ devant $T_0$. La limite du crochet de Q42 est alors nulle, d'où $1-K/r_0=0$. Dans cette approximation,

$$\boxed{K=r_0}$$

$$\boxed{T(r)=T_0\left(\frac{r_0}{r}\right)^{2/7}}$$

**IV.B — La mission Parker Solar Probe**

### Q44
#### Solution
À $r_p = 9{,}6 R_s$ avec $r_0 = 1{,}2 R_s$ et $T_0 = 10^6$ K :

$$\boxed{T(r_p) = 10^6 \times \left(\frac{1{,}2}{9{,}6}\right)^{2/7} \approx 10^6 \times 0{,}55 \approx 5{,}5 \times 10^5\ \text{K}}$$

La température du plasma est très supérieure à $1400\ \mathrm K$. Si le bouclier était en équilibre thermique avec lui, il dépasserait donc sa limite de résistance. Or, d'après Q39, $n_e(r_p)\sim10^{11}\ \mathrm{m}^{-3}$. Dans ce milieu très ténu, la quantité d'énergie transmise par les particules dépend aussi de leur faible densité.

Le modèle de Q43 donne la densité de flux thermique radial **dans la couronne**,

$$j_r(r_p)=\frac{2\lambda(T(r_p))T(r_p)}{7r_p}\simeq 4{,}8\times 10^{-2}\ \mathrm{W\,m^{-2}}.$$

Ce flux ne mesure pas la puissance reçue par le bouclier. Sa température dépend notamment du rayonnement solaire absorbé et de la chaleur qu'il évacue. **Le bouclier peut donc suffire, mais les données ne permettent pas de garantir que sa température reste inférieure à $1400\ \mathrm K$.**

### Q45
#### Solution
Le demi-grand axe de l'orbite elliptique est $a = (r_p + r_a)/2 = (0{,}046 + 0{,}73)/2 = 0{,}388$ u.a. $= 5{,}82 \times 10^{10}$ m. La troisième loi de Kepler $T^2 = 4\pi^2 a^3/(\mathcal{G}M_s)$ donne :

$$\boxed{T = 2\pi\sqrt{\frac{a^3}{\mathcal{G}M_s}} = 2\pi\sqrt{\frac{(5{,}82 \times 10^{10})^3}{6{,}674 \times 10^{-11} \times 1{,}99 \times 10^{30}}} \approx 7{,}7 \times 10^6\ \text{s} \approx 89\ \text{jours}}$$

### Q46
#### Solution
L'énergie mécanique par unité de masse sur une ellipse de demi-grand axe $a$ vaut $-\mathcal G M_s/(2a)$. En l'évaluant au périhélie, on obtient

$$\frac{v_p^2}{2}-\frac{\mathcal G M_s}{r_p}=-\frac{\mathcal G M_s}{2a}.$$

Avec $r_p=0{,}046\ \text{u.a.}=6{,}90\times10^9\ \mathrm m$, il vient

$$\boxed{v_p = \sqrt{\mathcal{G}M_s\left(\frac{2}{r_p} - \frac{1}{a}\right)} \approx \sqrt{1{,}328 \times 10^{20} \times 2{,}73 \times 10^{-10}} \approx 1{,}9 \times 10^5\ \text{m/s} \approx 190\ \text{km/s}}$$

### Q47
#### Solution
Aux périhélie ($\theta = 0$) et aphélie ($\theta = \pi$) : $r_p = p/(1+e)$ et $r_a = p/(1-e)$. En résolvant :

$$\boxed{e = \frac{r_a - r_p}{r_a + r_p} \approx \frac{0{,}73 - 0{,}046}{0{,}776} \approx 0{,}88}$$

$$\boxed{p = \frac{2 r_a r_p}{r_a + r_p} \approx \frac{2 \times 0{,}73 \times 0{,}046}{0{,}776}\ \text{u.a.} \approx 0{,}087\ \text{u.a.} \approx 1{,}3 \times 10^{10}\ \text{m}}$$

### Q48
#### Solution
On conserve les données orbitales de Q45, sans arrondir $p$ ni $e$ avant le calcul de l'angle. Comme $r_p=6{,}90\times10^9\ \mathrm m$ et $r_{10}=6{,}96\times10^9\ \mathrm m$, les deux passages à la distance $r_{10}$ ont lieu aux angles $\pm\theta_{10}$, avec

$$\theta_{10}=\arccos\!\left(\frac{p/r_{10}-1}{e}\right)\simeq 0{,}192\ \mathrm{rad}.$$

La force est centrale. La conservation du moment cinétique par unité de masse donne $r^2\dot\theta=r_pv_p$, car la vitesse au périhélie est orthogonale au rayon. Par symétrie,

$$\Delta t=\frac{2}{r_pv_p}\int_0^{\theta_{10}}\left(\frac{p}{1+e\cos\theta}\right)^2\,d\theta.$$

Sur cet arc, $r_p^2\leq r^2\leq r_{10}^2$. On en déduit l'encadrement

$$\frac{2\theta_{10}r_p}{v_p}\leq\Delta t\leq\frac{2\theta_{10}r_{10}^2}{r_pv_p}.$$

Les bornes valent environ $3{,}87$ et $3{,}94\ \mathrm h$, ce qui suffit pour estimer

$$\boxed{\Delta t\simeq 1{,}4\times10^4\ \mathrm s\simeq3{,}9\ \mathrm h}$$

Ce résultat est très sensible à la valeur du périhélie. Avec l'unité astronomique arrondie de l'énoncé, Q45 donne $r_p\simeq9{,}91R_s$. Si l'on retient plutôt $r_p=9{,}6R_s$ indiqué en Q44 et le même aphélie, on obtient $\theta_{10}\simeq0{,}416\ \mathrm{rad}$ et, par intégration numérique, **environ $8{,}2\ \mathrm h$**.

## Partie V — Correction de trajectoire

**V.A — Propulseur à hydrazine**

### Q49
#### Solution
La décomposition catalytique de l'hydrazine s'écrit :

$$\boxed{\mathrm{N_2H_4\,(l)} \longrightarrow \mathrm{N_2\,(g)} + 2\,\mathrm{H_2\,(g)}}$$

C'est un moteur à **monergol** : un seul produit, stockable liquide, est embarqué (pas d'oxydant ni de système d'allumage, grande fiabilité). La décomposition produit des gaz chauds qui se détendent dans la tuyère et sont éjectés à grande vitesse ; par conservation de la quantité de mouvement, la sonde reçoit une poussée. Les produits sont de petites molécules (M = 28 et 2 g/mol), donc légères, ce qui favorise une grande vitesse d'éjection.

### Q50
#### Solution
Un **catalyseur** est une espèce chimique qui **accélère** une réaction en proposant un chemin réactionnel d'énergie d'activation plus faible, sans intervenir dans l'équation bilan : elle est régénérée en fin de réaction et n'apparaît pas dans le bilan de matière.

### Q51
#### Solution
Par la loi de Hess, avec $\Delta_f H^\circ(\mathrm{N_2\,(g)}) = 0$ et $\Delta_f H^\circ(\mathrm{H_2\,(g)}) = 0$ (éléments dans leur état standard) :

$$\Delta_r H^\circ = [0 + 2 \times 0] - \Delta_f H^\circ(\mathrm{N_2H_4}) = -50{,}6\ \text{kJ}\cdot\text{mol}^{-1} < 0$$

$$\boxed{\Delta_r H^\circ = -50{,}6\ \text{kJ}\cdot\text{mol}^{-1} < 0 \; : \text{ la réaction est exothermique}}$$

(c'est la raison pour laquelle $\Delta_f H^\circ$ de l'hydrazine est positif : sa formation a coûté de l'énergie, restituée à la décomposition).

### Q52
#### Solution
L'évolution est adiabatique et la pression extérieure est constante. Si le seul travail est celui des forces de pression et si les états initial et final sont en équilibre mécanique avec l'extérieur, alors $\Delta H=Q=0$.

Pour une mole d'hydrazine liquide initialement à $298\ \mathrm K$, on décompose le bilan en deux étapes fictives. On fait d'abord réagir totalement l'hydrazine à $298\ \mathrm K$, puis on chauffe les gaz produits jusqu'à $T_f$. Avec des capacités thermiques molaires constantes, le bilan par mole d'hydrazine s'écrit

$$\Delta_r H^\circ + \left[C_{P,m}^\circ(\mathrm{N_2})+2C_{P,m}^\circ(\mathrm{H_2})\right]\Delta T=0.$$

Seuls les produits sont chauffés dans cette seconde étape.

$$\boxed{\Delta T = \frac{-\Delta_r H^\circ}{29{,}1 + 2 \times 28{,}8} = \frac{50{,}6 \times 10^3}{86{,}7} \approx 5{,}8 \times 10^2\ \text{K}}$$

Si la chambre part de 298 K, elle atteint environ **880 K**.

### Q53
#### Solution
On peut intégrer les capacités thermiques molaires des gaz entre $T_i$ et $T_f$ en tenant compte de leur variation avec la température. On peut aussi tenir compte de l'échauffement du catalyseur et des parois, des pertes thermiques et d'une éventuelle décomposition incomplète. Si le liquide entre à une température différente de la température de référence, il faut corriger son enthalpie initiale.

**V.B — Synthèse de l'hydrazine**

### Q54
#### Solution
En assimilant l'activité de l'eau à l'unité, le quotient de la seconde réaction est

$$Q_r=\frac{a(\mathrm{N_2H_4})\,a(\mathrm{Cl^-})}{a(\mathrm{NH_2Cl})\,a(\mathrm{NH_3})\,a(\mathrm{HO^-})}.$$

À température fixée, augmenter l'activité de l'ammoniac, les autres activités restant inchangées, diminue $Q_r$ sans modifier $K^\circ$. À partir de l'équilibre, on obtient alors $Q_r<K^\circ$. L'évolution dans le sens direct est favorisée, ce qui augmente le rendement en hydrazine par rapport à la monochloramine introduite.

### Q55
#### Solution
L'ammoniac est en excès d'un facteur 500. Même à conversion totale, sa concentration varie d'au plus $0{,}2\,\%$. En notant $C=[\mathrm{NH_2Cl}]$ et $k'=k[\mathrm{NH_3}]_0$, l'hypothèse $\alpha=1$ conduit à $-dC/dt=k'C$, soit

$$\ln\!\left(\frac{C_0}{C(t)}\right)=k't.$$

Avec les données du tableau 2, on obtient

$$
\begin{array}{c|rrrrrrr}
t\ (\mathrm{min}) & 0 & 10 & 20 & 30 & 50 & 70 & 90\\
\hline
\ln(C_0/C) & 0 & 0{,}073 & 0{,}145 & 0{,}217 & 0{,}357 & 0{,}503 & 0{,}644
\end{array}
$$

Pour $t>0$, les rapports $\ln(C_0/C)/t$ vont de $7{,}13$ à $7{,}26$ en unités de $10^{-3}\ \mathrm{min^{-1}}$. Ces valeurs s'écartent de moins de 2 % les unes des autres. **Les données sont compatibles avec l'ordre 1** en monochloramine.

### Q56
#### Solution
La pente de la droite ajustée en imposant le passage par l'origine vaut $k'\simeq 7{,}17\times10^{-3}\ \mathrm{min}^{-1}$. En divisant par $[\mathrm{NH_3}]_0=1{,}00\ \mathrm{mol\,L^{-1}}$, on trouve

$$\boxed{k = \frac{7{,}17 \times 10^{-3}\ \text{min}^{-1}}{1{,}00\ \text{mol}\cdot\text{L}^{-1}} \approx 7{,}2 \times 10^{-3}\ \text{L}\cdot\text{mol}^{-1}\cdot\text{min}^{-1} \; \left(\approx 1{,}2 \times 10^{-4}\ \text{L}\cdot\text{mol}^{-1}\cdot\text{s}^{-1}\right)}$$

### Q57
#### Solution
On mesure expérimentalement la constante de vitesse $k$ à **plusieurs températures** (en thermostatant le milieu réactionnel).

La loi d'Arrhenius $k = A\,e^{-E_a/(\mathcal{R}T)}$ donne $\ln k = \ln A - \dfrac{E_a}{\mathcal{R}}\dfrac{1}{T}$ : le tracé de $\ln k$ en fonction de $1/T$ est une droite de pente $-E_a/\mathcal{R}$, d'où l'on tire l'**énergie d'activation** $E_a$.

### Q58
#### Solution
Avec $T_1=300{,}45\ \mathrm K$ et $T_2\simeq403\ \mathrm K$, la loi d'Arrhenius donne

$$
\begin{aligned}
\frac{k(T_2)}{k(T_1)}
&=\exp\!\left[\frac{E_a}{\mathcal R}\left(\frac{1}{T_1}-\frac{1}{T_2}\right)\right]\\
&\simeq\exp\!\left[\frac{74\,000}{8{,}314}\left(\frac{1}{300{,}45}-\frac{1}{403}\right)\right]\\
&\simeq 1{,}88\times10^3.
\end{aligned}
$$

En utilisant la pente ajustée de Q56 avant arrondi, $k(T_2)\simeq13{,}5\ \mathrm{L\,mol^{-1}\,min^{-1}}$. L'ammoniac est encore en large excès (30 moles pour une mole de monochloramine). Dans le modèle de pseudo-ordre 1, $k'=k(T_2)[\mathrm{NH_3}]_0\simeq404\ \mathrm{min^{-1}}$, d'où

$$\boxed{t_{1/2} = \frac{\ln 2}{k'} \approx \frac{0{,}693}{404}\ \text{min} \approx 1{,}7 \times 10^{-3}\ \text{min} \approx 0{,}10\ \text{s}}$$

Cette estimation suppose que la loi cinétique simplifiée reste valable aux concentrations et à la température de synthèse.

### Q59
#### Solution
À température fixée, $K_e=a(\mathrm{H_3O^+})a(\mathrm{HO^-})$ et $a(\mathrm{H_3O^+})=10^{-\mathrm{pH}}$. Ainsi $10^{\mathrm{pH}}=a(\mathrm{HO^-})/K_e$. Dans l'approximation des solutions diluées, $a(\mathrm{HO^-})\simeq[\mathrm{HO^-}]/c^\circ$ avec $c^\circ=1\ \mathrm{mol\,L^{-1}}$.

En posant $k_{\mathrm{HO^-}}=k_2/(K_e c^\circ)$, on obtient

$$\boxed{k\simeq k_1+k_{\mathrm{HO^-}}[\mathrm{HO^-}]}$$

La vitesse est donc la somme de deux contributions,

$$v\simeq k_1[\mathrm{NH_2Cl}][\mathrm{NH_3}]+k_{\mathrm{HO^-}}[\mathrm{HO^-}][\mathrm{NH_2Cl}][\mathrm{NH_3}].$$

Cette somme est compatible avec **deux voies parallèles**, l'une indépendante du pH et l'autre accélérée par les ions hydroxyde. Dans une interprétation par catalyse basique, l'ion qui intervient comme catalyseur est régénéré. Il faut distinguer ce rôle cinétique de la consommation stœchiométrique de $\mathrm{HO^-}$ dans le bilan global.

**V.C — Analyse de la pureté de l'hydrazine**

### Q60
#### Solution
D'après le spectre de la figure 8, le coefficient d'absorption molaire de l'azine est maximal à **$455\ \mathrm{nm}$**. À épaisseur de cuve fixée, la pente $\partial A/\partial c=\varepsilon(\lambda)l$ est donc maximale. C'est là que la mesure est **la plus sensible aux variations de concentration**. De plus, au sommet de la bande, une petite erreur de réglage de la longueur d'onde influe peu sur l'absorbance.

### Q61
#### Solution
La figure 8 (droite) met en évidence la **loi de Beer-Lambert** :

$$\boxed{A = \varepsilon(\lambda)\, l\, c}$$

- $A$ : absorbance (sans unité) ;
- $\varepsilon(\lambda = 455\ \text{nm}) = 58\,050$ L·mol⁻¹·cm⁻¹ : **coefficient d'absorption molaire** ;
- $l = 1$ cm : **épaisseur** de la cuve traversée ;
- $c$ : **concentration** de l'espèce absorbante (azine) en mol/L.

La droite $A = 0{,}05805\,x$ avec $x$ en µmol/L correspond bien à $\varepsilon l = 58\,050 \times 10^{-6}$ L/µmol (cuve de 1 cm).

### Q62
#### Solution
Protocole de dilution au 1/100 : prélever **$1{,}00$ mL** de solution mère à l'aide d'une **pipette jaugée de 1 mL** ; l'introduire dans une **fiole jaugée de 100 mL** ; compléter au trait de jauge avec de l'eau distillée ; boucher et homogénéiser par retournements. Le facteur de dilution est $100/1 = 100$. (On peut aussi opérer en deux dilutions successives au 1/10, ou avec une pipette de 10 mL et une fiole de 1 L.)

### Q63
#### Solution
La formation de l'azine prend du temps. Le délai de 20 minutes permet d'attendre la stabilisation de l'absorbance. Le dosage suppose que la réaction avec le PDAB en excès est alors quantitative. Une mesure prématurée conduirait à une absorbance trop faible et à une **sous-estimation** de la teneur.

### Q64
#### Solution
D'après la loi de Beer-Lambert dans $S_1$ :

$$c_{azine}(S_1) = \frac{A_1}{\varepsilon l} = \frac{0{,}90}{58\,050 \times 1} \approx 1{,}55 \times 10^{-5}\ \text{mol}\cdot\text{L}^{-1}$$

D'après la figure 7, une mole d'hydrazine consommée donne une mole d'azine. La quantité d'azine formée dans les $50\ \mathrm{mL}$ de $S_1$ est donc égale à la quantité d'hydrazine introduite avec les $5{,}0\ \mathrm{mL}$ de $S_0$. On a ainsi

$$c(\mathrm{N_2H_4},S_0)\times 5{,}0\ \mathrm{mL}=c_{\mathrm{azine}}(S_1)\times 50\ \mathrm{mL}.$$

$$\boxed{c(\mathrm{N_2H_4}, S_0) = 10 \times 1{,}55 \times 10^{-5} \approx 1{,}55 \times 10^{-4}\ \text{mol}\cdot\text{L}^{-1}}$$

### Q65
#### Solution
$S_0$ résulte d'une dilution au 1/100 000 de la solution obtenue en portant un volume $V$ d'échantillon à $2V$ : la concentration de l'échantillon vaut donc :

$$c_{\text{éch}} = 2 \times 10^5 \times c(S_0) = 2 \times 10^5 \times 1{,}55 \times 10^{-4} \approx 31{,}0\ \text{mol}\cdot\text{L}^{-1}$$

On assimile la masse volumique de l'échantillon à celle de l'hydrazine liquide, soit $\rho=1{,}005\ \mathrm{g/mL}=1005\ \mathrm{g/L}$. Avec $M=32{,}0\ \mathrm{g/mol}$, la teneur massique vaut $w=c_{\text{éch}}M/\rho$, d'où

$$\boxed{w = \frac{31{,}0 \times 32{,}0}{1005} \approx 0{,}987 \; \text{soit} \approx 98{,}7\ \%}$$

**Conclusion.** La teneur massique estimée est de $98{,}7\,\%$, inférieure au seuil de $99{,}5\,\%$. D'après cette mesure, l'échantillon ne satisfait pas au critère du grade spatial.

## Bilan

- **Partie I (couronne solaire, température)** : atmosphère isotherme de gaz parfait → loi de Boltzmann $n = n_0 e^{-z/H}$, hauteur d'échelle $H = k_B T/(mg_s)$ ; en symétrie sphérique $g(r) = g_s R_s^2/r^2$ et $n(r) = n'_0\exp[-(R_s/H)(1-R_s/r)]$ (ln n affine en 1/r) → $T \sim 10^6$ K.
  Ionisation du fer : photon d'énergie $\geq 355$ eV (λ ≤ 3,5 nm, domaine X) ; chocs électron-ion : $T > E_1/(3k_B) \approx 1{,}4 \times 10^6$ K. Élargissement Doppler thermique : $\Delta\lambda = \lambda_0\sqrt{k_BT/(m_{Fe}c^2)}$ → $T \approx 1{,}9 \times 10^6$ K pour la raie verte de FeXIV.
- **Partie II (contenu électronique)** : OPPH, $\vec{\Pi} = \varepsilon_0 c E^2\vec{u}_z$, $I = \varepsilon_0 c E_0^2/2$ ; diffusion Thomson $\sigma = (8\pi/3)r_e^2 = 6{,}65 \times 10^{-29}$ m² ; colonne : $I(h) = I(0)e^{-N\sigma}$, $f \approx N\sigma$, $\bar n_e \approx 3{,}6 \times 10^{13}$ m⁻³.
- **Partie III (radio)** : plasma conducteur $\sigma(\omega) = n_e e^2/(i m_e\omega)$, dispersion $k^2 = (\omega^2-\omega_p^2)/c^2$, propagation ssi $\omega > \omega_p$ ; oscillations plasma $\omega = \omega_p$ (équations linéarisées III.1–III.3).
  $f_p \approx 90$ MHz à $n_0 = 10^{14}$ m⁻³, au-dessus de la fréquence de coupure ionosphérique → l'onde atteint le sol ; sursaut de type III : $v = -(2r^2/(f b R_s))\,df/dt \approx 10^8$ m/s $\approx c/3$.
- **Partie IV (milieu interplanétaire, PSP)** — La loi de Fourier avec $\lambda\propto T^{5/2}$ conduit à $T(r)=T_0(r_0/r)^{2/7}$. À $9{,}6R_s$, le plasma est à $5{,}5\times10^5\ \mathrm{K}$. La température du bouclier exige un bilan des échanges thermiques.
  La période est d'environ 89 jours, avec $v_p\simeq190\ \mathrm{km/s}$, $e\simeq0{,}88$ et $p\simeq0{,}087$ u.a. À $r\leq 10R_s$, la loi des aires donne 3,9 h avec le périhélie de Q45 et 8,2 h avec celui de Q44.
- **Partie V (hydrazine)** : $\mathrm{N_2H_4(l) \to N_2(g) + 2H_2(g)}$, $\Delta_rH^\circ = -50{,}6$ kJ/mol (exothermique), $\Delta T_{adiabatique,monobare} \approx 5{,}8 \times 10^2$ K.
  Cinétique Raschig : ordre 1 en $\mathrm{NH_2Cl}$ ($k \approx 7{,}2 \times 10^{-3}$ L·mol⁻¹·min⁻¹ à 27,3 °C), Arrhenius $E_a = 74$ kJ/mol → $t_{1/2} \approx 0{,}1$ s à 130 °C avec 30 mol/L de $\mathrm{NH_3}$.
  La loi $k = k_1 + k_2 10^{\mathrm{pH}}$ est compatible avec deux voies dont une catalysée par $\mathrm{HO^-}$ ; titrage Beer-Lambert à 455 nm : $c(S_0) \approx 1{,}55 \times 10^{-4}$ mol/L, teneur massique ≈ 98,7 % < 99,5 % (échantillon non conforme).
