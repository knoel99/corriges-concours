# Centrale-Supélec MP — Physique-chimie 1 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Physique-chimie 1 du concours Centrale-Supélec, filière MP, session 2018 (4 h, calculatrices autorisées). Le sujet porte sur la **couronne solaire** et s'articule en **cinq parties et 65 questions** :

- **Partie I — Température dans la couronne solaire** (Q1–Q19) : modèle d'atmosphère isotherme en champ de pesanteur (uniforme puis sphérique), loi de Boltzmann, hauteur d'échelle ; ionisation du fer (FeXIV) et énergie de photon ; énergie cinétique moyenne et chocs ; élargissement Doppler thermique des raies ;
- **Partie II — Densité volumique d'électrons dans la couronne** (Q20–Q28) : onde plane progressive harmonique dans le vide, vecteur de Poynting, intensité ; diffusion Thomson par un électron (section efficace) ; contenu électronique d'une colonne coronale et densité moyenne ;
- **Partie III — Rayonnement radio de la couronne** (Q29–Q39) : propagation dans un plasma (conductivité complexe, pulsation plasma, relation de dispersion) ; oscillations plasma (équations couplées, pulsation plasma) ; sursaut radio de type III et vitesse des particules excitatrices ;
- **Partie IV — Prolongement de la couronne dans l'espace interplanétaire** (Q40–Q48) : conduction thermique à λ ∝ T^(5/2), profil de température, mission Parker Solar Probe (loi de Kepler, ellipse, vitesse au périhélie, durée passée à r ≤ 10 R_s) ;
- **Partie V — Correction de trajectoire** (Q49–Q65) : propulseur à hydrazine (décomposition catalytique, bilan enthalpique, ΔT adiabatique monobare) ; synthèse Raschig (cinétique, ordre, constante de vitesse, énergie d'activation, temps de demi-réaction, catalyse par HO⁻) ; titrage spectrophotométrique de l'hydrazine (loi de Beer-Lambert, dilutions, teneur massique).

**Limite de la source** : le sujet est une extraction texte où les figures 1 à 8 sont des images sans texte. L'axe de la figure 3 (log T de 5,9 à 6,7) et la droite d'étalonnage de la figure 8 (A = 0,05805 x, R² = 0,9999) sont lisibles dans le texte ; les positions des courbes de la figure 3 sont des lectures graphiques signalées comme telles. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée.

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

$$\boxed{n_2(r) = n'_0 \exp\left[-\frac{R_s}{H}\left(1 - \frac{R_s}{r}\right)\right], \qquad H = \frac{k_B T}{m g_s}}$$

### Q6
#### Solution
Le modèle prévoit que $\ln n_e$ est **affine en $1/r$**, de pente $R_s/H$ (en $n_e$ quelconque, le facteur 2 entre particules et électrons est absorbé dans $n'_0$). Avec le tableau 1, entre $r = 1{,}1 R_s$ et $r = 1{,}5 R_s$ :

$$\frac{n_e(1{,}1 R_s)}{n_e(1{,}5 R_s)} = \frac{3{,}5 \times 10^{14}}{3 \times 10^{13}} \approx 11{,}7 = \exp\left[\frac{R_s}{H}\left(\frac{1}{1{,}1} - \frac{1}{1{,}5}\right)\right]$$

d'où $R_s/H = \ln(11{,}7)/0{,}2424 \approx 10{,}1$, soit $H \approx R_s/10 \approx 7{,}0 \times 10^7$ m. Les points intermédiaires du tableau donnent la même pente à quelques pour cent près : le modèle est pertinent. Alors :

$$\boxed{T = \frac{m g_s H}{k_B} \approx \frac{8{,}37 \times 10^{-28} \times 274 \times 7{,}0 \times 10^7}{1{,}381 \times 10^{-23}} \approx 1{,}1 \times 10^6\ \text{K}}$$

soit une température de l'ordre de $10^6$ K, cohérente avec la partie I.B.

**I.B — Présence de fer hautement ionisé**

### Q7
#### Solution
Un photon incident peut ioniser FeXIII en FeXIV si son énergie dépasse $E_1 = 355$ eV :

$$\frac{hc}{\lambda} \geq E_1 \quad \Longleftrightarrow \quad \lambda \leq \frac{hc}{E_1}$$

$$\boxed{\lambda_{max} = \frac{hc}{E_1} = \frac{6{,}626 \times 10^{-34} \times 2{,}998 \times 10^8}{355 \times 1{,}602 \times 10^{-19}} \approx 3{,}5 \times 10^{-9}\ \text{m} = 3{,}5\ \text{nm}}$$

**Condition** : $\lambda \leq 3{,}5$ nm. Ce domaine est celui des **rayons X** (X mous / UV extrême).

### Q8
#### Solution
Par le théorème de l'équipartition (3 degrés de liberté de translation) :

$$\boxed{\langle E_c \rangle = \frac{3}{2} k_B T}$$

### Q9
#### Solution
L'ionisation est probable si la somme des énergies cinétiques moyennes de l'électron et de l'ion FeXIII dépasse $E_1$ :

$$\frac{3}{2} k_B T + \frac{3}{2} k_B T \geq E_1 \quad \Longleftrightarrow \quad T \geq \frac{E_1}{3 k_B}$$

$$\boxed{T \geq \frac{355 \times 1{,}602 \times 10^{-19}}{3 \times 1{,}381 \times 10^{-23}} \approx 1{,}4 \times 10^6\ \text{K}}$$

La température de la couronne est donc de l'ordre de **$10^6$ K**.

### Q10
#### Solution
Sur la figure 3, la fraction massique de chaque ion passe par un maximum à une température caractéristique (lecture graphique) : la courbe **FeXII** culmine vers $\log T \approx 6{,}1$ et la courbe **FeXV** vers $\log T \approx 6{,}3$. Les régions les plus émissives sont donc :

$$\boxed{T_{\text{FeXII}} \approx 10^{6{,}1} \approx 1{,}3 \times 10^6\ \text{K} \quad (\text{image à } 19{,}5\ \text{nm})}$$

$$\boxed{T_{\text{FeXV}} \approx 10^{6{,}3} \approx 2 \times 10^6\ \text{K} \quad (\text{image à } 28{,}4\ \text{nm})}$$

(valeurs lues au maximum des courbes de la figure 3, image non OCRisée).

### Q11
#### Solution
Chaque état d'ionisation du fer n'existe de manière abondante que dans une **plage de température étroite** (figure 3) : chaque raie émise par un ion donné est donc un **thermomètre** de la région où cet ion domine. Observer des raies de plusieurs états d'ionisation permet de **cartographier la structure thermique de la couronne** (par exemple des régions actives plus chaudes que la couronne calme) et, par les rapports d'intensité de raies, d'estimer aussi la densité électronique.

### Q12
#### Solution
À $T \sim 10^6$ K, on a $k_B T \sim 86$ eV, très supérieur à l'énergie d'ionisation de l'hydrogène (13,6 eV) : l'hydrogène y est **totalement ionisé**, il ne reste aucun électron lié, donc aucune transition possible et aucune raie. Le fer, de numéro atomique élevé ($Z = 26$), conserve des électrons liés même lorsqu'il a perdu 13 électrons ; les transitions de ces ions hautement chargés (par exemple la raie verte à 530,3 nm de FeXIV) ont des énergies de l'ordre de $k_B T$ et sont efficacement excitées par les chocs électroniques à ces températures : leurs raies sont intenses malgré la faible abondance du fer.

**I.C — Des raies d'émission très larges**

### Q13
#### Solution
L'effet décrit est l'**effet Doppler thermique** : le mouvement aléatoire des ions émetteurs élargit la raie autour de $\nu_0$ (élargissement Doppler thermique).

### Q14
#### Solution
La relation Doppler $\nu \approx (1 - (\vec{v}\cdot\vec{u})/c)\nu_0$ donne $\nu - \nu_0 = -(\nu_0/c)(\vec{v}\cdot\vec{u})$. Par définition de l'écart type :

$$\boxed{\Delta\nu = \sqrt{\langle(\nu - \nu_0)^2\rangle_i} = \frac{\nu_0}{c} \sqrt{\langle(\vec{v}\cdot\vec{u})^2\rangle_i}}$$

### Q15
#### Solution
Par equipartition de l'énergie cinétique sur les 3 degrés de liberté :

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
Avec $m_{Fe} = M_{Fe}/\mathcal{N}_A = 55{,}8 \times 10^{-3}/6{,}02 \times 10^{23} = 9{,}27 \times 10^{-26}$ kg, $\lambda_0 = 530{,}3$ nm et $\Delta\lambda = 0{,}03$ nm :

$$T = \frac{m_{Fe} c^2}{k_B}\left(\frac{\Delta\lambda}{\lambda_0}\right)^2$$

$$\boxed{T \approx \frac{9{,}27 \times 10^{-26} \times (2{,}998 \times 10^8)^2}{1{,}381 \times 10^{-23}} \times \left(\frac{0{,}03}{530{,}3}\right)^2 \approx 1{,}9 \times 10^6\ \text{K}}$$

### Q19
#### Solution
On trouve $\log T \approx 6{,}29$. Sur la figure 3, la courbe de FeXIV (ion émetteur de la raie verte) culmine précisément vers $\log T \approx 6{,}2$–$6{,}3$ : la température déduite de la largeur de raie est **cohérente** avec l'abondance maximale de FeXIV (lecture graphique).

## Partie II — Densité volumique d'électrons dans la couronne solaire

**II.A — Intensité d'une onde plane progressive harmonique**

### Q20
#### Solution
L'onde est plane, progressive, harmonique, polarisée rectilignement : $\vec{E}$ et $\vec{B}$ sont **transverses** (orthogonaux à $\vec{u}_z$), orthogonaux entre eux, avec $\vec{B} = (\vec{u}_z \wedge \vec{E})/c$ et $E = cB$ ; $\vec{E}$ et $\vec{B}$ sont **en phase**. La relation de dispersion est **linéaire** :

$$\boxed{\omega = c k}$$

(le milieu est assimilé au vide, non dispersif, d'indice $n = 1$).

### Q21
#### Solution
Le vecteur de Poynting vaut $\vec{\Pi} = \vec{E} \wedge \vec{B}/\mu_0$. Avec $B = E/c$ et $\vec{u}_z \wedge \vec{E} = c\vec{B}$ :

$$\boxed{\vec{\Pi} = \frac{E^2}{\mu_0 c}\vec{u}_z = \varepsilon_0 c E^2\, \vec{u}_z}$$

### Q22
#### Solution
L'intensité est la puissance surfacique moyenne : $I = \langle \vec{\Pi}\cdot\vec{u}_z\rangle = \varepsilon_0 c \langle E^2\rangle$. Pour $E = E_0\cos(\omega t - kz)$, $\langle E^2\rangle = E_0^2/2$ :

$$\boxed{I = \frac{1}{2}\varepsilon_0 c E_0^2}$$

**II.B — Diffusion par les électrons de la couronne K**

### Q23
#### Solution
Il faut que la force magnétique de Lorentz soit négligeable devant la force électrique : $e v B \ll e E$, soit $v \ll E/B = c$. **Condition** : mouvement non relativiste, $v \ll c$. Ordre de grandeur : la vitesse d'oscillation de l'électron est $v \sim eE_0/(m_e\omega)$ ; même pour la lumière solaire intense à la base de la couronne ($I \sim 6 \times 10^7$ W/m², $E_0 = \sqrt{2I/(\varepsilon_0 c)} \sim 2 \times 10^5$ V/m, $\omega \sim 4 \times 10^{15}$ rad/s), on trouve $v \sim 10$ m/s $\ll c$ : la condition est vérifiée avec une grande marge.

### Q24
#### Solution
On peut traiter le champ comme **uniforme** à l'échelle du mouvement de l'électron si l'amplitude du déplacement $x_0$ est très petite devant la longueur d'onde $\lambda$ : $x_0 \ll \lambda$. Avec $x_0 = eE_0/(m_e\omega^2) \sim 3 \times 10^{-15}$ m et $\lambda \sim 5 \times 10^{-7}$ m, la condition est vérifiée : on se ramène à une particule chargée dans un champ électrique uniforme harmonique.

### Q25
#### Solution
**Dimension** : $\sigma = \langle P\rangle/I$ a la dimension d'une puissance sur une puissance surfacique, soit $\text{W}/(\text{W}\cdot\text{m}^{-2}) = \text{m}^2$ : c'est bien une section.

Équation du mouvement (force magnétique négligée, Q23) : $m_e \ddot{x} = -e E_0\cos\omega t$, d'où en régime établi $a(t) = -(eE_0/m_e)\cos\omega t$ et $\langle a^2\rangle = e^2E_0^2/(2m_e^2)$. La puissance moyenne rayonnée est :

$$\langle P\rangle = \frac{e^2 \langle a^2\rangle}{6\pi\varepsilon_0 c^3} = \frac{e^4 E_0^2}{12\pi\varepsilon_0 c^3 m_e^2}$$

Avec $I = \varepsilon_0 c E_0^2/2$ (Q22) :

$$\boxed{\sigma = \frac{\langle P\rangle}{I} = \frac{e^4}{6\pi\varepsilon_0^2 m_e^2 c^4} = \frac{8\pi}{3} r_e^2 = 6{,}65 \times 10^{-29}\ \text{m}^2}$$

où $r_e = e^2/(4\pi\varepsilon_0 m_e c^2) = 2{,}82 \times 10^{-15}$ m est le rayon classique de l'électron (diffusion Thomson, indépendante de $\omega$).

**II.C — Contenu électronique de la couronne**

### Q26
#### Solution
Bilan de puissance sur une tranche d'épaisseur $dz$ : la puissance diffusée par les $n_e(z) S\,dz$ électrons de la tranche est $dP = \sigma I(z) n_e(z) S\,dz$, et elle est prélevée sur le faisceau : $S\,dI = -dP$. Donc :

$$\frac{dI}{dz} = -\sigma n_e(z) I$$

$$\boxed{I(h) = I(0)\exp\left(-\sigma\int_0^h n_e(z)\,dz\right) = e^{-N\sigma} I(0), \qquad N = \int_0^h n_e(z)\,dz}$$

### Q27
#### Solution
Si $N\sigma \ll 1$, $e^{-N\sigma} \approx 1 - N\sigma$. La fraction de la puissance incidente diffusée par la colonne est $f = 1 - I(h)/I(0)$ :

$$\boxed{f \approx N\sigma}$$

### Q28
#### Solution
$N = f/\sigma = 10^{-6}/6{,}65 \times 10^{-29} \approx 1{,}50 \times 10^{22}$ m$^{-2}$. La colonne observable a pour hauteur $h = 0{,}6 R_s = 0{,}6 \times 6{,}96 \times 10^8 = 4{,}18 \times 10^8$ m, d'où :

$$\boxed{\bar{n}_e = \frac{N}{h} = \frac{1{,}50 \times 10^{22}}{4{,}18 \times 10^8} \approx 3{,}6 \times 10^{13}\ \text{m}^{-3}}$$

cohérent avec les valeurs du tableau 1 (quelques $10^{13}$–$10^{14}$ m$^{-3}$ entre 1,1 et 1,5 $R_s$).

## Partie III — Rayonnement radio de la couronne solaire

**III.A — Propagation dans un plasma**

### Q29
#### Solution
Hypothèses : plasma d'hydrogène totalement ionisé, localement neutre et dilué ; les **protons sont immobiles** ($m_p \gg m_e$) ; les électrons sont **libres** (pas de force de rappel) et en régime linéaire (petites perturbations) ; les **collisions sont négligeables** ($\omega\tau \gg 1$, conducteur de Drude sans frottement) ; le champ magnétique de l'onde est négligé (mouvement non relativiste). L'équation du mouvement d'un électron en régime harmonique $e^{i\omega t}$ s'écrit $i m_e \omega \vec{v} = -e\vec{E}$, d'où $\vec{j} = -n_e e\vec{v}$ :

$$\boxed{\sigma(\omega) = \frac{n_e e^2}{i m_e \omega}}$$

(conductivité purement imaginaire : le courant est en quadrature arrière sur le champ).

### Q30
#### Solution
Avec $\vec{j} = \sigma \vec{E}$, l'équation de Maxwell-Ampère s'écrit $\nabla\wedge\vec{B} = \mu_0\vec{j} + \mu_0\varepsilon_0\partial\vec{E}/\partial t$. Pour une onde plane $e^{i(\omega t - kx)}$ selon $\vec{u}_x$, combinée à l'équation de Maxwell-Faraday, il vient $k^2 = \omega^2/c^2 - i\mu_0\omega\sigma$. Avec $\sigma = n_e e^2/(i m_e\omega)$ :

$$\boxed{k^2 = \frac{\omega^2 - \omega_p^2}{c^2}, \qquad \omega_p^2 = \frac{n_e e^2}{\varepsilon_0 m_e}}$$

soit la relation de dispersion $\omega^2 = \omega_p^2 + c^2 k^2$.

### Q31
#### Solution
La propagation (onde plane progressive, $k$ réel) exige :

$$\boxed{\omega > \omega_p}$$

Si $\omega < \omega_p$, $k$ est imaginaire pur : l'onde est **évanescente** (amplitude décroissant exponentiellement), il y a réflexion totale à l'interface ; le plasma se comporte comme un milieu opaque.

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
L'équation de Maxwell-Gauss $\nabla\cdot\vec{E} = \rho/\varepsilon_0$ se projette ici sur $\vec{u}_x$ :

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

En éliminant $N$, $V$ et $E_0$ (par exemple $V = \omega N/(k n_0)$ et $E_0 = eN/(ik\varepsilon_0)$, puis $i\omega m_e V = -eE_0$) :

$$\boxed{\omega^2 = \frac{n_0 e^2}{m_e \varepsilon_0} = \omega_p^2}$$

La pulsation est nécessairement la **pulsation plasma** $\omega_p = \sqrt{n_0 e^2/(m_e\varepsilon_0)}$ : ce sont des oscillations propres, indépendantes de $k$.

**III.C — Sursaut radio**

### Q37
#### Solution
La fréquence du rayonnement émis à la pulsation plasma vaut $f_p = \omega_p/(2\pi)$ :

$$\boxed{f_p = \frac{1}{2\pi}\sqrt{\frac{n_0 e^2}{m_e \varepsilon_0}} = \frac{1}{2\pi}\sqrt{\frac{10^{14} \times (1{,}602 \times 10^{-19})^2}{9{,}109 \times 10^{-31} \times 8{,}854 \times 10^{-12}}} \approx 9{,}0 \times 10^7\ \text{Hz} \approx 90\ \text{MHz}}$$

### Q38
#### Solution
**Oui**, ce rayonnement atteint l'atmosphère terrestre et la traverse. La fréquence plasma de l'ionosphère (couche F, $n_e \sim 10^{12}$ m$^{-3}$) vaut $f_p \sim 9$ MHz : comme $90$ MHz $\gg 9$ MHz, l'onde n'est pas réfléchie par l'ionosphère ; elle franchit l'atmosphère (au-dessus de la fréquence de coupure ionosphérique, « fenêtre radio ») et atteint le sol, où les radiotélescopes la détectent.

### Q39
#### Solution
La fréquence d'émission est la fréquence plasma locale : $f^2 = K n_e$ avec $K = e^2/(4\pi^2\varepsilon_0 m_e) \approx 80{,}6$ SI. Avec $n_e(r) = N_1 e^{b R_s/r}$ ($N_1 = 4 \times 10^{10}$ m$^{-3}$, $b \approx 10$) :

$$2f\frac{df}{dt} = K\frac{dn_e}{dt} = K v\frac{dn_e}{dr} = -v\,f^2\,\frac{b R_s}{r^2}$$

d'où :

$$\boxed{v = -\frac{2r^2}{f\,b R_s}\frac{df}{dt}}$$

Le balayage de 120 MHz à 75 MHz en 1 s correspond, via $n_e = f^2/K$, à $r$ passant de $\approx 1{,}19 R_s$ à $\approx 1{,}34 R_s$ (car $bR_s/r = \ln(n_e/N_1)$). Avec $\Delta r \approx 0{,}15 R_s \approx 1{,}0 \times 10^8$ m en $\Delta t = 1$ s :

$$\boxed{v \approx 1{,}0 \times 10^8\ \text{m/s} \approx \frac{c}{3}}$$

**Commentaire** : les particules perturbatrices sont des électrons très rapides, de vitesse relativiste ($\sim c/3$, énergie cinétique $\sim 30$ keV), bien supérieure à la vitesse du son locale ; c'est cohérent avec l'interprétation des sursauts de type III, excités par des faisceaux d'électrons éjectés lors des éruptions.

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
En régime permanent sans autre échange que diffusif, la conservation de l'énergie s'écrit $\overrightarrow{\nabla}\cdot\vec{j}_t = 0$. En symétrie sphérique, $T = T(r)$ et $\vec{j}_t = -\lambda(T)\dfrac{dT}{dr}\vec{u}_r$, donc :

$$\frac{1}{r^2}\frac{d}{dr}\left(r^2 \lambda(T)\frac{dT}{dr}\right) = 0 \quad\Longrightarrow\quad r^2\lambda(T)\frac{dT}{dr} = -C\ (\text{constante})$$

Avec $\lambda(T) = \lambda_0 (T/T_0)^{5/2}$ et en posant $u = (T/T_0)^{7/2}$ (de sorte que $du/dr = (7/2)(T/T_0)^{5/2}(1/T_0)\,dT/dr$) :

$$r^2\frac{du}{dr} = \text{constante} \quad\Longrightarrow\quad u \text{ est affine en } \frac{1}{r}$$

La condition $T(r_0) = T_0$ donne finalement :

$$\boxed{T(r) = T_0\left[1 - K\left(\frac{1}{r_0} - \frac{1}{r}\right)\right]^{2/7}}$$

(forme annoncée par l'énoncé : $T$ affine de $1/r$ à une puissance près, $K$ constante homogène à une longueur, non déterminée ici).

### Q43
#### Solution
Très loin du Soleil, $1/r \to 0$ et $T \ll T_0$ : il faut $1 - K/r_0 \approx 0$, donc :

$$\boxed{K = r_0 \qquad \text{et} \qquad T(r) = T_0\left(\frac{r_0}{r}\right)^{2/7}}$$

### Q44
#### Solution
À $r_p = 9{,}6 R_s$ avec $r_0 = 1{,}2 R_s$ et $T_0 = 10^6$ K :

$$\boxed{T(r_p) = 10^6 \times \left(\frac{1{,}2}{9{,}6}\right)^{2/7} \approx 10^6 \times 0{,}55 \approx 5{,}5 \times 10^5\ \text{K}}$$

Cette température de plasma dépasse largement les 1400 K du bouclier. **Mais** la couronne est extrêmement ténue à cette distance ($n_e \sim 10^{11}$ m$^{-3}$ d'après le modèle de la partie III) : le flux conductif $j_t = \lambda\,|dT/dr| \approx 0{,}05$ W/m² y est négligeable devant le flux radiatif solaire ($\sim 7 \times 10^5$ W/m² à 9,6 $R_s$). La température du bouclier est donc fixée par son **bilan radiatif** ($\sim 1400$ K), et non par la température cinétique du plasma : **le bouclier thermique est suffisant**.

**IV.B — La mission Parker Solar Probe**

### Q45
#### Solution
Le demi-grand axe de l'orbite elliptique est $a = (r_p + r_a)/2 = (0{,}046 + 0{,}73)/2 = 0{,}388$ u.a. $= 5{,}82 \times 10^{10}$ m. La troisième loi de Kepler $T^2 = 4\pi^2 a^3/(\mathcal{G}M_s)$ donne :

$$\boxed{T = 2\pi\sqrt{\frac{a^3}{\mathcal{G}M_s}} = 2\pi\sqrt{\frac{(5{,}82 \times 10^{10})^3}{6{,}674 \times 10^{-11} \times 1{,}99 \times 10^{30}}} \approx 7{,}7 \times 10^6\ \text{s} \approx 89\ \text{jours}}$$

### Q46
#### Solution
La vitesse au périhélie se déduit de la formule de Bernoulli (vis-viva) $v^2 = \mathcal{G}M_s(2/r - 1/a)$ évaluée en $r = r_p = 4{,}6 \times 10^{-2}$ u.a. $= 6{,}9 \times 10^9$ m :

$$\boxed{v_p = \sqrt{\mathcal{G}M_s\left(\frac{2}{r_p} - \frac{1}{a}\right)} \approx \sqrt{1{,}328 \times 10^{20} \times 2{,}73 \times 10^{-10}} \approx 1{,}9 \times 10^5\ \text{m/s} \approx 190\ \text{km/s}}$$

### Q47
#### Solution
Aux périhélie ($\theta = 0$) et aphélie ($\theta = \pi$) : $r_p = p/(1+e)$ et $r_a = p/(1-e)$. En résolvant :

$$\boxed{e = \frac{r_a - r_p}{r_a + r_p} \approx \frac{0{,}73 - 0{,}046}{0{,}776} \approx 0{,}88}$$

$$\boxed{p = \frac{2 r_a r_p}{r_a + r_p} \approx \frac{2 \times 0{,}73 \times 0{,}046}{0{,}776}\ \text{u.a.} \approx 0{,}087\ \text{u.a.} \approx 1{,}3 \times 10^{10}\ \text{m}}$$

### Q48
#### Solution
Le temps passé à $r \leq r_{10}$ s'obtient par la deuxième loi de Kepler (vitesse aréolaire constante), via l'anomalie excentrique $E$ définie par $r = a(1 - e\cos E)$. Le seuil $r_{10} = 10 R_s = 6{,}96 \times 10^9$ m correspond à :

$$\cos E_1 = \frac{1 - r_{10}/a}{e} \approx \frac{1 - 0{,}1196}{0{,}881} \approx 0{,}9988 \quad\Rightarrow\quad E_1 \approx 0{,}048\ \text{rad}$$

L'anomalie moyenne à cet instant est $M_1 = E_1 - e\sin E_1 \approx 5{,}8 \times 10^{-3}$ rad, et le temps total passé à l'intérieur, pour une révolution de période $T$, est $\Delta t = (2M_1/2\pi)\,T = M_1 T/\pi$ :

$$\boxed{\Delta t \approx \frac{5{,}8 \times 10^{-3} \times 7{,}7 \times 10^6}{\pi}\ \text{s} \approx 1{,}4 \times 10^4\ \text{s} \approx 3{,}9\ \text{h} \approx 0{,}16\ \text{jour}}$$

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
En transformation **adiabatique** ($Q = 0$) et **monobare** ($P = P_{ext}$ constante), le premier principe donne $\Delta H = Q_P = 0$. Pour une mole de $\mathrm{N_2H_4}$ décomposée, en négligeant la capacité thermique du liquide devant celles des gaz produits :

$$\Delta H \approx \Delta_r H^\circ + \left[C_{P,m}^\circ(\mathrm{N_2}) + 2 C_{P,m}^\circ(\mathrm{H_2})\right]\Delta T = 0$$

$$\boxed{\Delta T = \frac{-\Delta_r H^\circ}{29{,}1 + 2 \times 28{,}8} = \frac{50{,}6 \times 10^3}{86{,}7} \approx 5{,}8 \times 10^2\ \text{K}}$$

Si la chambre part de 298 K, elle atteint environ **880 K**.

### Q53
#### Solution
On peut améliorer le modèle en prenant en compte : la **capacité thermique du liquide** $\mathrm{N_2H_4}$ et sa variation avec $T$ ; la dépendance en température des $C_{P,m}^\circ$ des gaz ; la **dissociation partielle** des produits ($\mathrm{H_2}$, $\mathrm{N_2}$) à haute température, qui absorbe de l'énergie ; une décomposition **incomplète** (équilibre chimique) ; les **pertes thermiques** vers les parois (la transformation n'est pas parfaitement adiabatique) et par rayonnement.

**V.B — Synthèse de l'hydrazine**

### Q54
#### Solution
$\mathrm{NH_3}$ est un **réactif** de la seconde étape. Un large excès de $\mathrm{NH_3}$ diminue le quotient réactionnel $Q_r$ (dénominateur de $Q_r$ augmenté) : tant que $Q_r < K^\circ$, la réaction évolue dans le sens direct. Par le **principe de Le Chatelier**, déplacer l'équilibre vers la droite améliore le **rendement** de la réaction en $\mathrm{N_2H_4}$ produit par quantité de monochloramine (réactif coûteux) engagée.

### Q55
#### Solution
$\mathrm{NH_3}$ est en large excès ($1{,}00$ mol/L contre $2{,}00 \times 10^{-3}$ mol/L) : sa concentration reste quasiment constante, et la loi $v = k[\mathrm{NH_2Cl}]^\alpha[\mathrm{NH_3}]$ se réduit à $v \approx k' [\mathrm{NH_2Cl}]^\alpha$ avec $k' = k[\mathrm{NH_3}]$. Pour $\alpha = 1$, la loi intégrée $\ln([\mathrm{NH_2Cl}]_0/[\mathrm{NH_2Cl}]) = k't$ doit donner une droite passant par l'origine. Avec le tableau 2, $\ln(2{,}00 \times 10^{-3}/[\mathrm{NH_2Cl}])$ vaut 0 ; 0,072 ; 0,145 ; 0,217 ; 0,357 ; 0,503 ; 0,642 à $t$ = 0 ; 10 ; 20 ; 30 ; 50 ; 70 ; 90 min : le rapport à $t$ reste constant, égal à $\approx 7{,}2 \times 10^{-3}$ min⁻¹. **L'hypothèse $\alpha = 1$ est validée** (ordre 1 par rapport à la monochloramine).

### Q56
#### Solution
La pente de la droite précédente est $k' = k[\mathrm{NH_3}]_0$ :

$$\boxed{k = \frac{7{,}2 \times 10^{-3}\ \text{min}^{-1}}{1{,}00\ \text{mol}\cdot\text{L}^{-1}} \approx 7{,}2 \times 10^{-3}\ \text{L}\cdot\text{mol}^{-1}\cdot\text{min}^{-1} \; \left(\approx 1{,}2 \times 10^{-4}\ \text{L}\cdot\text{mol}^{-1}\cdot\text{s}^{-1}\right)}$$

### Q57
#### Solution
On mesure expérimentalement la constante de vitesse $k$ à **plusieurs températures** (en thermostatant le milieu réactionnel). La loi d'Arrhenius $k = A\,e^{-E_a/(\mathcal{R}T)}$ donne $\ln k = \ln A - \dfrac{E_a}{\mathcal{R}}\dfrac{1}{T}$ : le tracé de $\ln k$ en fonction de $1/T$ est une droite de pente $-E_a/\mathcal{R}$, d'où l'on tire l'**énergie d'activation** $E_a$.

### Q58
#### Solution
À 27,3 °C = 300,45 K, on a mesuré $k \approx 7{,}2 \times 10^{-3}$ L·mol⁻¹·min⁻¹. À 130 °C = 403 K, par Arrhenius avec $E_a = 74{,}0$ kJ/mol :

$$k(403\ \text{K}) = k(300{,}45\ \text{K})\exp\left[\frac{E_a}{\mathcal{R}}\left(\frac{1}{300{,}45} - \frac{1}{403}\right)\right] \approx 7{,}2 \times 10^{-3} \times e^{7{,}54} \approx 13{,}5\ \text{L}\cdot\text{mol}^{-1}\cdot\text{min}^{-1}$$

$\mathrm{NH_3}$ (30 mol/L) reste en large excès devant $\mathrm{NH_2Cl}$ (1 mol/L) : pseudo-ordre 1, $k' = k[\mathrm{NH_3}]_0 \approx 13{,}5 \times 30 \approx 4{,}0 \times 10^2$ min⁻¹, et :

$$\boxed{t_{1/2} = \frac{\ln 2}{k'} \approx \frac{0{,}693}{404}\ \text{min} \approx 1{,}7 \times 10^{-3}\ \text{min} \approx 0{,}10\ \text{s}}$$

La demi-réaction est quasi instantanée dans les conditions réelles de synthèse.

### Q59
#### Solution
Par définition du pH, $10^{pH} = 1/[\mathrm{H_3O^+}]$, et comme $[\mathrm{HO^-}] = K_e/[\mathrm{H_3O^+}] = K_e \times 10^{pH}$ (en unités mol/L), le second terme s'écrit $k_2 \times 10^{pH} = (k_2/K_e)\,[\mathrm{HO^-}]$. La constante de vitesse est donc la somme de deux contributions :

$$\boxed{k = k_1 + k_{\mathrm{HO^-}}[\mathrm{HO^-}]}$$

ce qui traduit **deux chemins réactionnels en parallèle** : l'un indépendant du pH (constante $k_1$), l'autre **catalysé par les ions hydroxyde** $\mathrm{HO^-}$ (constante $k_2/K_e$). La réaction est d'autant plus rapide que le pH est élevé.

**V.C — Analyse de la pureté de l'hydrazine**

### Q60
#### Solution
On se place au **maximum d'absorption de l'azine**, $\lambda_{max} = 455$ nm (figure 8, gauche) : c'est là que le coefficient d'absorption molaire $\varepsilon$ est maximal, donc que l'absorbance $A = \varepsilon l c$ est la plus grande pour une concentration donnée — **sensibilité maximale** et erreur relative minimale. C'est aussi loin du domaine d'absorption intense du réactif PDAB (excessif), qui absorbe aux courtes longueurs d'onde : on limite ainsi les interférences.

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
Il faut attendre **20 minutes** que la réaction de formation de l'azine soit **terminée** : le PDAB étant en large excès, la réaction évolue jusqu'à épuisement de l'hydrazine ; l'absorbance atteint alors sa valeur maximale et stable, proportionnelle à la quantité d'hydrazine initialement présente. Une mesure prématurée conduirait à une absorbance trop faible et à une **sous-estimation** de la teneur.

### Q64
#### Solution
D'après la loi de Beer-Lambert dans $S_1$ :

$$c_{azine}(S_1) = \frac{A_1}{\varepsilon l} = \frac{0{,}90}{58\,050 \times 1} \approx 1{,}55 \times 10^{-5}\ \text{mol}\cdot\text{L}^{-1}$$

La stœchiométrie de la réaction (figure 7) est 1 mol de $\mathrm{N_2H_4}$ pour 1 mol d'azine formée, donc $c(\mathrm{N_2H_4}, S_1) = 1{,}55 \times 10^{-5}$ mol/L. La préparation de $S_1$ (5,0 mL de $S_0$ dans une fiole de 50 mL) réalise une dilution au 1/10 :

$$\boxed{c(\mathrm{N_2H_4}, S_0) = 10 \times 1{,}55 \times 10^{-5} \approx 1{,}55 \times 10^{-4}\ \text{mol}\cdot\text{L}^{-1}}$$

### Q65
#### Solution
$S_0$ résulte d'une dilution au 1/100 000 de la solution obtenue en portant un volume $V$ d'échantillon à $2V$ : la concentration de l'échantillon vaut donc :

$$c_{\text{éch}} = 2 \times 10^5 \times c(S_0) = 2 \times 10^5 \times 1{,}55 \times 10^{-4} \approx 31{,}0\ \text{mol}\cdot\text{L}^{-1}$$

La teneur massique est $w = c_{\text{éch}} M/\rho$ avec $\rho = 1{,}005$ g/mL $= 1005$ g/L et $M = 32{,}0$ g/mol :

$$\boxed{w = \frac{31{,}0 \times 32{,}0}{1005} \approx 0{,}987 \; \text{soit} \approx 98{,}7\ \%}$$

**Conclusion** : la teneur massique en hydrazine (≈ 98,7 %, soit ≈ 99 %) est **inférieure aux 99,5 % exigés** pour le grade spatial : l'échantillon analysé n'est pas conforme.

## Bilan

- **Partie I (couronne solaire, température)** : atmosphère isotherme de gaz parfait → loi de Boltzmann $n = n_0 e^{-z/H}$, hauteur d'échelle $H = k_B T/(mg_s)$ ; en symétrie sphérique $g(r) = g_s R_s^2/r^2$ et $n(r) = n'_0\exp[-(R_s/H)(1-R_s/r)]$ (ln n affine en 1/r) → $T \sim 10^6$ K. Ionisation du fer : photon d'énergie $\geq 355$ eV (λ ≤ 3,5 nm, domaine X) ; chocs électron-ion : $T \geq E_1/(3k_B) \approx 1{,}4 \times 10^6$ K. Élargissement Doppler thermique : $\Delta\lambda = \lambda_0\sqrt{k_BT/(m_{Fe}c^2)}$ → $T \approx 1{,}9 \times 10^6$ K pour la raie verte de FeXIV.
- **Partie II (contenu électronique)** : OPPH, $\vec{\Pi} = \varepsilon_0 c E^2\vec{u}_z$, $I = \varepsilon_0 c E_0^2/2$ ; diffusion Thomson $\sigma = (8\pi/3)r_e^2 = 6{,}65 \times 10^{-29}$ m² ; colonne : $I(h) = I(0)e^{-N\sigma}$, $f \approx N\sigma$, $\bar n_e \approx 3{,}6 \times 10^{13}$ m⁻³.
- **Partie III (radio)** : plasma conducteur $\sigma(\omega) = n_e e^2/(i m_e\omega)$, dispersion $k^2 = (\omega^2-\omega_p^2)/c^2$, propagation ssi $\omega > \omega_p$ ; oscillations plasma $\omega = \omega_p$ (équations linéarisées III.1–III.3) ; $f_p \approx 90$ MHz à $n_0 = 10^{14}$ m⁻³, au-dessus de la fréquence de coupure ionosphérique → l'onde atteint le sol ; sursaut de type III : $v = -(2r^2/(f b R_s))\,df/dt \approx 10^8$ m/s $\approx c/3$.
- **Partie IV (milieu interplanétaire, PSP)** : loi de Fourier, $\lambda \propto T^{5/2}$ ; en régime permanent $r^2\lambda(T)\,dT/dr = $ cte → $T(r) = T_0(r_0/r)^{2/7}$ ; à 9,6 $R_s$ le plasma est à $\sim 5 \times 10^5$ K mais le flux conductif y est négligeable (milieu ténu) → le bouclier (1400 K, bilan radiatif) suffit. Kepler : $T \approx 89$ j, $v_p \approx 190$ km/s, $e \approx 0{,}88$, $p \approx 0{,}087$ u.a. ; durée à $r \leq 10 R_s$ : ≈ 1,4 × 10⁴ s ≈ 3,9 h par révolution (anomalie excentrique).
- **Partie V (hydrazine)** : $\mathrm{N_2H_4(l) \to N_2(g) + 2H_2(g)}$, $\Delta_rH^\circ = -50{,}6$ kJ/mol (exothermique), $\Delta T_{adiabatique,monobare} \approx 5{,}8 \times 10^2$ K ; cinétique Raschig : ordre 1 en $\mathrm{NH_2Cl}$ ($k \approx 7{,}2 \times 10^{-3}$ L·mol⁻¹·min⁻¹ à 27,3 °C), Arrhenius $E_a = 74$ kJ/mol → $t_{1/2} \approx 0{,}1$ s à 130 °C avec 30 mol/L de $\mathrm{NH_3}$ ; $k = k_1 + k_2 10^{pH}$ = deux chemins dont un catalysé par $\mathrm{HO^-}$ ; titrage Beer-Lambert à 455 nm : $c(S_0) \approx 1{,}55 \times 10^{-4}$ mol/L, teneur massique ≈ 98,7 % < 99,5 % (échantillon non conforme).
- **Limites** : les lectures sur les figures 3 et 4 (positions des maxima des courbes d'ionisation) sont des lectures graphiques sur images non OCRisées, signalées comme telles ; le reste des réponses est déductible du texte et des données numériques.
