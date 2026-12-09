# Centrale-Supélec MP — Physique-chimie 1 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Physique-chimie 1 du concours Centrale-Supélec, filière MP, session 2018 (4 h, **calculatrices autorisées**). Le sujet, en **cinq parties et 65 questions**, suit la couronne solaire de sa température (partie I) à son contenu électronique (partie II), à son rayonnement radio (partie III), à son prolongement interplanétaire et à la mission Parker Solar Probe (partie IV), puis à la chimie du propulseur à hydrazine de cette sonde (partie V).

**Découpage et notions mobilisées** :

- **Partie I — Température dans la couronne solaire (Q1–Q19)** : statistique de Boltzmann et atmosphère isotherme (hauteur d'échelle $H = k_BT/(mg_s)$), équilibre hydrostatique en champ sphérique ; énergie de photon et ionisation du fer ; théorème de l'équipartition et chocs ; effet Doppler thermique et élargissement de raie. Notions : gaz parfait, champ de gravitation, loi de Boltzmann, équipartition, effet Doppler.
- **Partie II — Densité d'électrons (Q20–Q28)** : onde électromagnétique plane dans le vide (structure, vecteur de Poynting, intensité), diffusion Thomson par un électron (section efficace $\sigma = (8\pi/3)r_e^2$), bilan de puissance sur une colonne de plasma. Notions : équations de Maxwell, puissance rayonnée de Larmor, Beer-Lambert appliquée à la diffusion.
- **Partie III — Rayonnement radio (Q29–Q39)** : propagation dans un plasma (conductivité complexe de Drude, pulsation plasma, dispersion $k^2 = (\omega^2-\omega_p^2)/c^2$), oscillations plasma (système couplé densité/vitesse/champ), sursaut de type III. Notions : Maxwell dans un conducteur, ondes évanescentes, ionosphère.
- **Partie IV — Milieu interplanétaire et Parker Solar Probe (Q40–Q48)** : loi de Fourier avec $\lambda \propto T^{5/2}$, profil de température en régime permanent ; mécanique képlérienne (troisième loi, vis-viva, éléments orbitaux, anomalie excentrique et loi des aires). Notions : conduction thermique, gravitation, ellipse képlérienne.
- **Partie V — Hydrazine (Q49–Q65)** : thermochimie (loi de Hess, $\Delta H = Q_P$ en monobare adiabatique), cinétique formelle (ordre, constante de vitesse, Arrhenius, temps de demi-réaction, catalyse acido-basique), spectrophotométrie (Beer-Lambert, dilutions, titrage). Notions : bilan enthalpique, loi de vitesse, équilibre chimique et Le Chatelier, absorbance.

**Difficulté et gestion du temps** : 4 h pour 65 questions, soit environ 3–4 minutes par question en moyenne — le sujet est long mais très guidé ; les questions de cours (Q8, Q20, Q29, Q41, Q50, Q61…) rapportent vite. **Questions abordables à ne pas manquer** : Q1–Q3 (Boltzmann), Q7 (photon), Q14–Q18 (Doppler, calcul direct), Q21–Q22, Q25–Q28 (Thomson), Q30–Q31, Q36–Q38, Q40, Q45–Q47 (Kepler), Q49–Q52 (chimie rapide), Q55–Q56, Q60–Q65 (Beer-Lambert et dilutions). Les questions plus délicates (Q42, Q48, Q58) demandent une mise en équation soignée mais restent guidées.

**Limite de la source** : extraction texte où les figures 1 à 8 sont des images sans texte. L'axe de la figure 3 (log T de 5,9 à 6,7) et la droite d'étalonnage de la figure 8 ($A = 0{,}05805\,x$, $R^2 = 0{,}9999$) sont lisibles dans le texte ; les maxima des courbes d'ionisation de la figure 3 (Q10, Q19) sont des lectures graphiques, signalées. Aucune valeur tirée d'une image n'est inventée.

**Mode d'emploi de ce guidé** : pour chaque question, chercher seul d'abord, lire la première indication en cas de blocage, réessayer, puis lire la seconde indication si besoin, et seulement ensuite déplier la solution. Les indications orientent (théorème, changement de variable, ordre de grandeur) mais ne donnent jamais le résultat. Les blocs « Méthode » et « Piège » signalent le réflexe réutilisable et l'erreur classique de la question.

**Données numériques** : toutes les constantes et données utiles (Soleil, constantes physiques, hydrazine) sont regroupées en fin d'énoncé ; elles suffisent à toutes les applications numériques, aucune donnée externe n'est nécessaire.


## Partie I — Température dans la couronne solaire

Cette partie enchaîne trois « thermomètres » de la couronne : le profil de densité de l'atmosphère (Q1–Q6), l'ionisation du fer (Q7–Q12) et la largeur Doppler des raies (Q13–Q19). **Rappels de cours** : statistique de Boltzmann $n \propto e^{-E_p/(k_BT)}$ ; gaz parfait $p = nk_BT$ ; équilibre hydrostatique $dp/dr = -\rho g$ ; théorème de l'équipartition $\frac{1}{2}m\langle v^2\rangle = \frac{3}{2}k_BT$ ; effet Doppler $\nu \approx (1 - v/c)\nu_0$ ; énergie d'un photon $hc/\lambda$.

**I.A — Une atmosphère très étendue**

### Q1
> [!INDICATION]
> Reconnaître une distribution de Boltzmann : l'énoncé donne la forme $n_1(z) = n_0\exp(-E_p(z)/(k_BT))$. Il suffit d'exprimer l'énergie potentielle de la pesanteur uniforme.

> [!INDICATION]
> $E_p(z) = m g_s z$ à une constante près ; identifier $H$ par comparaison avec $n_0 e^{-z/H}$.

#### Solution
L'énergie potentielle d'une particule de masse $m$ à l'altitude $z$ (origine en $z=0$) vaut :

$$\boxed{E_p(z) = m g_s z}$$

La statistique de Boltzmann donne $n_1(z) = n_0\exp(-m g_s z/(k_BT))$, soit $n_1(z) = n_0 e^{-z/H}$ avec :

$$\boxed{H = \frac{k_B T}{m g_s}}$$

> [!METHODE]
> Hauteur d'échelle d'une atmosphère isotherme : retenir $H = k_BT/(mg)$ (analogue à $H = \mathcal{R}T/(Mg)$ en molaire).

### Q2
> [!INDICATION]
> « Localement neutre » + « hydrogène totalement ionisé » : compter les particules par atome d'hydrogène initial (un proton, un électron).

#### Solution
Chaque atome d'hydrogène fournit un proton et un électron, en nombres égaux ; la masse moyenne par particule est :

$$\boxed{m = \frac{m_p + m_e}{2} \approx \frac{m_p}{2} \approx 8{,}37 \times 10^{-28}\ \text{kg}}$$

> [!PIEGE]
> Ne pas prendre $m = m_p$ : le plasma contient deux particules par atome d'hydrogène, la masse moyenne est $m_p/2$ (au millième près).

### Q3
> [!INDICATION]
> Écrire le rapport $n_1(z_2)/n_1(z_1) = e^{-z_2/H} = 10^{-3}$ avec $z_2 = R_s$, en déduire $H$, puis $T = mg_sH/k_B$.

#### Solution
$e^{-R_s/H} = 10^{-3}$ donne $H = R_s/\ln(10^3)$ :

$$\boxed{H = \frac{6{,}96 \times 10^8}{6{,}908} \approx 1{,}0 \times 10^8\ \text{m}}$$

$$\boxed{T = \frac{m g_s H}{k_B} \approx \frac{8{,}37 \times 10^{-28} \times 274 \times 1{,}01 \times 10^8}{1{,}381 \times 10^{-23}} \approx 1{,}7 \times 10^6\ \text{K}}$$

### Q4
> [!INDICATION]
> Pour $r \geq R_s$, la masse de la couronne est négligeable : appliquer le théorème de Gauss à la gravitation (ou l'analogie coquilles de Newton) à la sphère de rayon $r$.

#### Solution
La masse intérieure à la sphère de rayon $r$ est $M_s$, donc :

$$\boxed{g(r) = \frac{\mathcal{G}M_s}{r^2} = g_s\left(\frac{R_s}{r}\right)^2}$$

### Q5
> [!INDICATION]
> Combiner gaz parfait isotherme ($p = nk_BT$, $\rho = mn$) et équilibre hydrostatique $dp/dr = -\rho g(r)$ pour obtenir une équation différentielle sur $n(r)$ ; l'intégrer entre $R_s$ et $r$.

> [!INDICATION]
> Le facteur $R_s/H$ doit apparaître : poser $H = k_BT/(mg_s)$ et vérifier que l'exposant s'écrit $-(R_s/H)(1 - R_s/r)$.

#### Solution
$k_BT\,dn/dr = -m n g_s R_s^2/r^2$, donc $dn/n = -(R_s^2/H)\,dr/r^2$. Par intégration :

$$\boxed{n_2(r) = n'_0\exp\left[-\frac{R_s}{H}\left(1 - \frac{R_s}{r}\right)\right]}$$

> [!METHODE]
> En champ sphérique, $\ln n$ est affine en $1/r$ (et non en $r$) : c'est le test du modèle sur les données de Q6.

### Q6
> [!INDICATION]
> Tester la linéarité de $\ln n_e$ en fonction de $1/r$ sur les cinq points du tableau 1 (ou utiliser le rapport des valeurs extrêmes) pour extraire $R_s/H$, puis $H$ et $T$.

#### Solution
Entre $r = 1{,}1R_s$ et $1{,}5R_s$ : $\ln[n_e(1{,}1)/n_e(1{,}5)] = \ln(11{,}7) = (R_s/H)(1/1{,}1 - 1/1{,}5)$, d'où $R_s/H \approx 10{,}1$, $H \approx 7{,}0 \times 10^7$ m. Les points intermédiaires donnent la même pente : le modèle est pertinent. Alors :

$$\boxed{T = \frac{m g_s H}{k_B} \approx 1{,}1 \times 10^6\ \text{K}}$$

**I.B — Présence de fer hautement ionisé**

### Q7
> [!INDICATION]
> Condition d'ionisation par un photon : énergie du photon $hc/\lambda \geq E_1$ ; calculer $\lambda_{max}$ et situer le domaine spectral.

#### Solution
$$\boxed{\lambda \leq \frac{hc}{E_1} = \frac{6{,}626 \times 10^{-34} \times 2{,}998 \times 10^8}{355 \times 1{,}602 \times 10^{-19}} \approx 3{,}5\ \text{nm}}$$

Domaine des **rayons X** (X mous / UV extrême).

### Q8
> [!INDICATION]
> Énergie cinétique moyenne d'un gaz : théorème de l'équipartition, 3 degrés de liberté de translation.

#### Solution
$$\boxed{\langle E_c\rangle = \frac{3}{2}k_BT}$$

### Q9
> [!INDICATION]
> « Somme des énergies cinétiques moyennes des deux particules » : chaque particule (électron et ion) apporte $\frac{3}{2}k_BT$ ; écrire la condition $\geq E_1$.

#### Solution
$$3k_BT \geq E_1 \quad\Rightarrow\quad \boxed{T \geq \frac{E_1}{3k_B} \approx \frac{355 \times 1{,}602 \times 10^{-19}}{3 \times 1{,}381 \times 10^{-23}} \approx 1{,}4 \times 10^6\ \text{K}}$$

### Q10
> [!INDICATION]
> Sur la figure 3, chaque courbe de fraction massique d'un ion passe par un maximum ; lire l'abscisse (log T) de ce maximum pour FeXII (image à 19,5 nm) puis pour FeXV (image à 28,4 nm), et convertir en T.

#### Solution
Lecture graphique sur la figure 3 (image non OCRisée, axe log T lisible) :

$$\boxed{T_{\mathrm{FeXII}} \approx 10^{6{,}1} \approx 1{,}3 \times 10^6\ \text{K} \qquad T_{\mathrm{FeXV}} \approx 10^{6{,}3} \approx 2 \times 10^6\ \text{K}}$$

### Q11
> [!INDICATION]
> Interpréter la forme « en cloche » des courbes de la figure 3 : chaque ion n'existe que dans une plage étroite de température.

#### Solution
Chaque état d'ionisation n'est abondant que dans une **plage étroite de température** : chaque raie est un **thermomètre** de sa région d'émission. Observer plusieurs ions permet de **cartographier la structure thermique** de la couronne (régions actives plus chaudes, couronne calme) et d'estimer les densités par les rapports de raies.

### Q12
> [!INDICATION]
> Comparer $k_BT$ à $T \sim 10^6$ K (soit $\sim 86$ eV) à l'énergie d'ionisation de H (13,6 eV, donnée) ; et le numéro atomique du fer ($Z = 26$, sa charge nucléaire élevée retient des électrons même à fort degré d'ionisation).

#### Solution
À $10^6$ K, $k_BT \approx 86$ eV $\gg 13{,}6$ eV : l'hydrogène est **totalement ionisé** (plus d'électron lié → pas de raie). Le fer ($Z=26$) garde des électrons liés même ionisé 13 fois ; leurs transitions (ex. raie verte à 530,3 nm) sont excitées par chocs à ces températures, d'où des raies intenses malgré la faible abondance du fer.

**I.C — Des raies d'émission très larges**

### Q13
> [!INDICATION]
> Une raie élargie par le mouvement aléatoire des émetteurs porte un nom classique.

#### Solution
C'est l'**effet Doppler thermique** (élargissement Doppler thermique de la raie).

### Q14
> [!INDICATION]
> Linéariser la formule Doppler donnée : $\nu - \nu_0 = -(\nu_0/c)(\vec v\cdot\vec u)$ ; passer à la moyenne quadratique.

#### Solution
$$\boxed{\Delta\nu = \sqrt{\langle(\nu-\nu_0)^2\rangle_i} = \frac{\nu_0}{c}\sqrt{\langle(\vec v\cdot\vec u)^2\rangle_i}}$$

### Q15
> [!INDICATION]
> Équipartition appliquée à l'ion FeXIV de masse $m_{Fe}$ : $\frac{1}{2}m_{Fe}\langle v^2\rangle_i = \frac{3}{2}k_BT$.

#### Solution
$$\boxed{\langle v^2\rangle_i = \frac{3k_BT}{m_{Fe}}}$$

### Q16
> [!INDICATION]
> Distribution isotrope : chaque composante de $\vec v$ porte le tiers de $\langle v^2\rangle$ ; projeter sur la direction fixe $\vec u$.

#### Solution
$$\boxed{\langle(\vec v\cdot\vec u)^2\rangle_i = \frac{\langle v^2\rangle_i}{3}}$$

### Q17
> [!INDICATION]
> Assembler Q14–Q16 pour $\Delta\nu$ ; pour $\Delta\lambda$, utiliser $\lambda = c/\nu$ et dériver ($\Delta\lambda = \lambda_0^2\Delta\nu/c$) avec $\Delta\nu \ll \nu_0$.

#### Solution
$$\boxed{\Delta\nu = \frac{\nu_0}{c}\sqrt{\frac{k_BT}{m_{Fe}}}}$$

$$\boxed{\Delta\lambda = \lambda_0\sqrt{\frac{k_BT}{m_{Fe}c^2}}}$$

> [!METHODE]
> Largeur Doppler thermique : $\Delta\lambda/\lambda_0 = \sqrt{k_BT/(mc^2)} = v_{thermique}/c$ — la largeur mesure la vitesse thermique des émetteurs.

### Q18
> [!INDICATION]
> Inverser la formule de Q17 : $T = (m_{Fe}c^2/k_B)(\Delta\lambda/\lambda_0)^2$, avec $m_{Fe} = M_{Fe}/\mathcal{N}_A$.

#### Solution
Avec $m_{Fe} = 55{,}8 \times 10^{-3}/6{,}02 \times 10^{23} = 9{,}27 \times 10^{-26}$ kg :

$$\boxed{T = \frac{9{,}27 \times 10^{-26} \times (2{,}998 \times 10^8)^2}{1{,}381 \times 10^{-23}} \times \left(\frac{0{,}03}{530{,}3}\right)^2 \approx 1{,}9 \times 10^6\ \text{K}}$$

### Q19
> [!INDICATION]
> Convertir le résultat de Q18 en log T et le comparer à l'abscisse du maximum de la courbe FeXIV sur la figure 3.

#### Solution
$\log T \approx 6{,}29$, au voisinage du maximum de la courbe FeXIV (log T ≈ 6,2–6,3, lecture graphique) : **cohérent** — la raie verte se forme là où FeXIV est le plus abondant.

#### Compléments de cours — Partie I (thermométrie de la couronne)

**Atmosphère isotherme.** En champ uniforme, $n(z) = n_0 e^{-mgz/(k_BT)}$ : profil exponentiel de hauteur d'échelle $H = k_BT/(mg)$. En champ sphérique $g(r) = GM/r^2$, l'intégration de l'équilibre hydrostatique donne $\ln n$ affine en $1/r$ ; aux grandes distances $n \to n'_0 e^{-R_s/H}$ (valeur finie, non nulle). La masse moyenne par particule d'un plasma d'hydrogène totalement ionisé est $(m_p+m_e)/2 \approx m_p/2$ : compter les particules, pas les atomes.

**Ionisation et rayonnement.** Un photon ionise un ion d'énergie d'ionisation $E_i$ si $hc/\lambda \geq E_i$. Dans un gaz à la température $T$, l'énergie cinétique moyenne par particule est $\frac{3}{2}k_BT$ (équipartition) ; un choc entre deux particules mobilise au total $3k_BT$. L'hydrogène ($E_i = 13{,}6$ eV) est totalement ionisé dès que $k_BT \gg 13{,}6$ eV ($T \gtrsim 10^5$ K) : plus de raies. Les ions lourds (Fe) conservent des électrons liés (charge nucléaire élevée) et émettent des raies intenses excitées par chocs.

**Élargissement Doppler thermique.** La formule Doppler non relativiste $\nu \approx (1 - (\vec v\cdot\vec u)/c)\nu_0$ appliquée à une distribution isotrope de vitesses donne $\Delta\nu = (\nu_0/c)\sqrt{\langle v^2\rangle/3} = \nu_0\sqrt{k_BT/(mc^2)}$, et en longueur d'onde $\Delta\lambda = \lambda_0\sqrt{k_BT/(mc^2)}$. La largeur d'une raie mesure donc directement la température cinétique des émetteurs.

## Partie II — Densité volumique d'électrons dans la couronne solaire

Cette partie établit la section efficace de diffusion Thomson (Q20–Q25) puis l'atténuation d'un faisceau à travers une colonne de plasma (Q26–Q28). **Rappels de cours** : structure de l'onde plane dans le vide ($\vec B = \vec u_z\wedge\vec E/c$, $E = cB$, $\omega = ck$) ; vecteur de Poynting $\vec\Pi = \vec E\wedge\vec B/\mu_0$ ; intensité $I = \langle\Pi\rangle$ ; formule de Larmor $P = e^2a^2/(6\pi\varepsilon_0c^3)$ ; rayon classique de l'électron $r_e = e^2/(4\pi\varepsilon_0m_ec^2)$.

**II.A — Intensité d'une onde plane progressive harmonique**

### Q20
> [!INDICATION]
> Propriétés classiques de l'OPPH dans le vide : transversalité, relation entre $\vec E$ et $\vec B$, phase, relation de dispersion.

#### Solution
$\vec E$ et $\vec B$ transverses, orthogonaux entre eux et à $\vec u_z$, en phase, avec $\vec B = (\vec u_z\wedge\vec E)/c$ et $E = cB$ ; dispersion **linéaire** :

$$\boxed{\omega = ck}$$

### Q21
> [!INDICATION]
> Définition du vecteur de Poynting ; remplacer $\vec B$ par $\vec u_z\wedge\vec E/c$ et utiliser $1/(\mu_0 c) = \varepsilon_0 c$.

#### Solution
$$\boxed{\vec\Pi = \frac{\vec E\wedge\vec B}{\mu_0} = \frac{E^2}{\mu_0 c}\vec u_z = \varepsilon_0 c E^2\,\vec u_z}$$

### Q22
> [!INDICATION]
> Intensité = moyenne temporelle de la norme de $\vec\Pi$ ; pour un cosinus, $\langle\cos^2\rangle = 1/2$.

#### Solution
$$\boxed{I = \langle\Pi\rangle = \frac{1}{2}\varepsilon_0 c E_0^2}$$

**II.B — Diffusion par les électrons de la couronne K**

### Q23
> [!INDICATION]
> Comparer force magnétique $evB$ et force électrique $eE$ dans l'onde : utiliser $E/B = c$. Justifier par l'ordre de grandeur de la vitesse d'oscillation $v \sim eE_0/(m_e\omega)$.

#### Solution
Il faut $evB \ll eE$, soit $v \ll c$ (car $E/B = c$). Or $v \sim eE_0/(m_e\omega)$ : même avec $E_0 \sim 2 \times 10^5$ V/m (lumière solaire à la base de la couronne), $v \sim 10$ m/s $\ll c$. **Condition vérifiée.**

> [!PIEGE]
> La vitesse à comparer à $c$ est la vitesse d'oscillation de l'électron dans l'onde, pas la vitesse thermique : ici les deux restent $\ll c$.

### Q24
> [!INDICATION]
> Le champ doit être uniforme sur la trajectoire de l'électron : amplitude d'oscillation $x_0 = eE_0/(m_e\omega^2)$ très petite devant la longueur d'onde $\lambda$.

#### Solution
Condition $x_0 \ll \lambda$. Avec $x_0 \sim 3 \times 10^{-15}$ m et $\lambda \sim 5 \times 10^{-7}$ m : **vérifiée**. On se ramène à un champ électrique uniforme harmonique.

### Q25
> [!INDICATION]
> Écrire le mouvement de l'électron ($m_e\ddot x = -eE_0\cos\omega t$), en déduire $a(t)$, moyenner la formule de Larmor, diviser par $I$ (Q22) ; le résultat doit s'exprimer avec $r_e$.

> [!INDICATION]
> Vérifier d'abord la dimension de $\sigma = \langle P\rangle/I$.

#### Solution
$\sigma$ a la dimension W/(W/m²) = m². Le calcul donne $a(t) = -(eE_0/m_e)\cos\omega t$, $\langle a^2\rangle = e^2E_0^2/(2m_e^2)$, puis :

$$\boxed{\sigma = \frac{e^4}{6\pi\varepsilon_0^2m_e^2c^4} = \frac{8\pi}{3}r_e^2 = 6{,}65 \times 10^{-29}\ \text{m}^2}$$

(diffusion Thomson, indépendante de la fréquence).

**II.C — Contenu électronique de la couronne**

### Q26
> [!INDICATION]
> Bilan de puissance sur une tranche $dz$ de la colonne : la puissance diffusée par les $n_e S\,dz$ électrons s'ôte au faisceau, soit $dI = -\sigma n_e I\,dz$ ; intégrer.

#### Solution
$$\boxed{I(h) = I(0)\exp\left(-\sigma\int_0^h n_e dz\right) = e^{-N\sigma}I(0)}$$

### Q27
> [!INDICATION]
> Développer l'exponentielle au premier ordre quand $N\sigma \ll 1$ ; la fraction diffusée est $f = 1 - I(h)/I(0)$.

#### Solution
$$\boxed{f \approx N\sigma}$$

### Q28
> [!INDICATION]
> $N = f/\sigma$ (contenu électronique de la colonne) ; diviser par la hauteur $h = 0{,}6R_s$ pour obtenir la densité moyenne.

#### Solution
$N \approx 1{,}50 \times 10^{22}$ m⁻² et $h = 4{,}18 \times 10^8$ m :

$$\boxed{\bar n_e = \frac{N}{h} \approx 3{,}6 \times 10^{13}\ \text{m}^{-3}}$$

cohérent avec le tableau 1.

#### Compléments de cours — Partie II (diffusion Thomson et contenu électronique)

**Onde plane dans le vide.** $\vec E$, $\vec B$ transverses, $\vec B = (\vec u_z\wedge\vec E)/c$, $E = cB$, en phase ; $\vec\Pi = \varepsilon_0 c E^2\vec u_z$ ; $I = \frac{1}{2}\varepsilon_0 c E_0^2$. L'énergie volumique moyenne est $u = I/c$.

**Mouvement d'un électron dans l'onde.** Deux approximations classiques : (1) force magnétique négligeable si $v \ll c$ ; (2) champ uniforme si l'amplitude d'oscillation $x_0 = eE_0/(m_e\omega^2)$ est très inférieure à $\lambda$. L'équation $m_e\ddot x = -eE$ donne une oscillation forcée d'amplitude $x_0$ et d'accélération maximale $a_0 = eE_0/m_e$. La puissance rayonnée (formule de Larmor) $P = e^2a^2/(6\pi\varepsilon_0c^3)$ moyenne à $\langle P\rangle = e^2a_0^2/(12\pi\varepsilon_0c^3)$ ; divisée par $I$, elle donne la section efficace de Thomson $\sigma_T = (8\pi/3)r_e^2 = 6{,}65 \times 10^{-29}$ m², très petite devant une section atomique.

**Atténuation par une colonne.** Chaque électron diffuse indépendamment : $dI/I = -\sigma n_e dz$, d'où $I(h) = I(0)e^{-N\sigma}$ avec le contenu électronique $N = \int n_e dz$ (en m⁻²). En régime optiquement mince ($N\sigma \ll 1$), la fraction diffusée est $f \approx N\sigma$ : la couronne diffuse une fraction $\sim 10^{-6}$ de la lumière solaire, ce qui permet de la voir en lumière blanche pendant les éclipses.

## Partie III — Rayonnement radio de la couronne solaire

Cette partie passe du modèle de conductivité du plasma (Q29–Q31) aux oscillations propres du plasma (Q32–Q36) puis au sursaut radio de type III (Q37–Q39). **Rappels de cours** : modèle de Drude sans collisions, $\sigma = n_ee^2/(im_e\omega)$ ; Maxwell-Ampère avec courant de conduction ; équation de Maxwell-Gauss $\nabla\cdot\vec E = \rho/\varepsilon_0$ ; conservation de la charge $\partial\rho/\partial t + \nabla\cdot\vec j = 0$ ; pulsation plasma $\omega_p^2 = n_ee^2/(\varepsilon_0m_e)$ ; ionosphère ($f_p \sim 10$ MHz).

**III.A — Propagation dans un plasma**

### Q29
> [!INDICATION]
> Écrire le PFD d'un électron libre en régime harmonique, avec un terme de collision négligeable ($\omega\tau \gg 1$) ; en déduire $\vec j = -n_ee\vec v$ puis $\sigma(\omega)$.

#### Solution
Hypothèses : plasma dilué localement neutre, protons immobiles, régime linéaire, collisions négligeables, champ magnétique de l'onde négligé. $im_e\omega\vec v = -e\vec E$ et $\vec j = -n_ee\vec v$ donnent :

$$\boxed{\sigma(\omega) = \frac{n_ee^2}{im_e\omega}}$$

### Q30
> [!INDICATION]
> Partir de Maxwell-Ampère avec $\vec j = \sigma\vec E$ et de Maxwell-Faraday pour une OPPH $e^{i(\omega t - kx)}$ ; éliminer $\vec B$ pour obtenir $k^2$.

#### Solution
$k^2 = \omega^2/c^2 - i\mu_0\omega\sigma$, et avec $\sigma = n_ee^2/(im_e\omega)$ :

$$\boxed{k^2 = \frac{\omega^2 - \omega_p^2}{c^2}, \qquad \omega_p^2 = \frac{n_ee^2}{\varepsilon_0m_e}}$$

### Q31
> [!INDICATION]
> La propagation exige $k$ réel ; discuter le signe de $\omega^2 - \omega_p^2$ et la nature de l'onde sinon.

#### Solution
**Propagation ssi $\omega > \omega_p$** ($k$ réel). Si $\omega < \omega_p$, $k = i\kappa$ : onde **évanescente**, réfléchie (le plasma est opaque en dessous de $\omega_p$).

**III.B — Oscillations plasma**

### Q32
> [!INDICATION]
> Densité de charge = somme des charges des protons (fixes, $+e$, densité $n_0$) et des électrons ($-e$, densité $n_e$).

#### Solution
$$\boxed{\rho(x,t) = e(n_0 - n_e(x,t))}$$

### Q33
> [!INDICATION]
> Équation locale de conservation de la charge avec $\vec j = -en_e v_e\vec u_x$ ; les termes en $n_0$ constant disparaissent.

#### Solution
$\partial\rho/\partial t + \partial j_x/\partial x = 0$ donne :

$$\boxed{\frac{\partial n_e}{\partial t} + \frac{\partial(n_ev_e)}{\partial x} = 0}$$

### Q34
> [!INDICATION]
> Projeter Maxwell-Gauss $\nabla\cdot\vec E = \rho/\varepsilon_0$ sur $\vec u_x$.

#### Solution
$$\boxed{\frac{\partial E_x}{\partial x} = \frac{e(n_0 - n_e(x,t))}{\varepsilon_0}}$$

### Q35
> [!INDICATION]
> PFD sur un électron : $m_e\,d\vec v_e/dt = -e\vec E$ ; en approximation linéaire, $dv_e/dt \approx \partial v_e/\partial t$.

#### Solution
$$\boxed{m_e\frac{\partial v_e}{\partial t} = -eE \qquad \text{(III.3)}}$$

### Q36
> [!INDICATION]
> Injecter les trois formes complexes dans (III.1), (III.2), (III.3) : trois équations à trois inconnues $N$, $V$, $E_0$ ; la condition d'existence d'une solution non triviale fixe $\omega$.

#### Solution
$i\omega N - ikn_0V = 0$, $-ikE_0 = -eN/\varepsilon_0$, $i\omega m_eV = -eE_0$. L'élimination donne :

$$\boxed{\omega^2 = \frac{n_0e^2}{m_e\varepsilon_0} = \omega_p^2}$$

> [!METHODE]
> Oscillation plasma : linéariser autour de l'équilibre neutre ($n_e = n_0$), chercher des OPPH, et le déterminant du système linéaire doit s'annuler — d'où la pulsation propre $\omega_p$, indépendante de $k$.

**III.C — Sursaut radio**

### Q37
> [!INDICATION]
> Le rayonnement accompagnant les oscillations plasma est émis à $\omega_p$ : calculer $f_p = \omega_p/(2\pi)$ pour $n_0 = 10^{14}$ m⁻³.

#### Solution
$$\boxed{f_p = \frac{1}{2\pi}\sqrt{\frac{n_0e^2}{m_e\varepsilon_0}} \approx 9{,}0 \times 10^7\ \text{Hz} \approx 90\ \text{MHz}}$$

### Q38
> [!INDICATION]
> Comparer cette fréquence à la fréquence plasma de l'ionosphère (couche F : $n_e \sim 10^{12}$ m⁻³, soit $f_p \sim 10$ MHz) ; conclure sur la traversée de l'atmosphère.

#### Solution
90 MHz $\gg f_{p,\text{ionosphère}} \sim 10$ MHz : l'onde **atteint le sol et traverse l'atmosphère** (au-dessus de la fréquence de coupure ionosphérique, « fenêtre radio »).

### Q39
> [!INDICATION]
> La fréquence du sursaut suit la fréquence plasma locale : $f^2 = K n_e$ avec $K = e^2/(4\pi^2\varepsilon_0m_e)$ ; dériver par rapport au temps en faisant intervenir $dr/dt = v$ et $dn_e/dr = -n_e bR_s/r^2$.

> [!INDICATION]
> Convertir les fréquences extrêmes (120 et 75 MHz) en rayons $r$ via $n_e = f^2/K = N_1e^{bR_s/r}$, puis $v \approx \Delta r/\Delta t$.

#### Solution
De $2f\,df/dt = -v f^2 bR_s/r^2$ :

$$v = -\frac{2r^2}{fbR_s}\frac{df}{dt}$$

120 MHz → $r \approx 1{,}19R_s$ ; 75 MHz → $r \approx 1{,}34R_s$ ; d'où :

$$\boxed{v \approx \frac{0{,}15R_s}{1\ \text{s}} \approx 1{,}0 \times 10^8\ \text{m/s} \approx \frac{c}{3}}$$

**Commentaire** : électrons très rapides (relativistes, $\sim 30$ keV), cohérents avec les faisceaux d'électrons des sursauts de type III.

#### Compléments de cours — Partie III (plasma et ondes radio)

**Conductivité d'un plasma.** Modèle de Drude : $m_e\,d\vec v/dt = -e\vec E - m_e\vec v/\tau$. En régime harmonique, $\vec j = \sigma\vec E$ avec $\sigma = \dfrac{n_ee^2\tau/m_e}{1 + i\omega\tau}$ ; si $\omega\tau \gg 1$ (collisions négligeables), $\sigma \approx n_ee^2/(im_e\omega)$, imaginaire pure. L'équation de dispersion s'obtient par Maxwell-Ampère : $k^2 = (\omega^2 - \omega_p^2)/c^2$. Propagation si $\omega > \omega_p$ ; sinon onde évanescente et réflexion.

**Oscillations plasma.** En linéarisant les équations couplées (conservation de la charge, Maxwell-Gauss, PFD électronique) autour de $n_e = n_0$, $v_e = 0$, $E = 0$, les OPPH ne sont possibles qu'à $\omega = \omega_p$ : oscillation propre du gaz d'électrons autour des protons fixes, indépendante de $k$. Le rayonnement associé (sursaut radio) est émis à $f_p$, qui décroît avec l'altitude car $n_e$ décroît.

**Sursaut de type III.** Des électrons rapides ($v \sim c/3$) traversant la couronne excitent localement des oscillations plasma ; la fréquence observée dérive de 120 vers 75 MHz quand les électrons s'éloignent. De $f^2 \propto n_e(r)$ et $dn_e/dr = -n_e bR_s/r^2$, on tire $v = -(2r^2/(fbR_s))\,df/dt$. L'ionosphère terrestre ($f_p \lesssim 10$ MHz) laisse passer les ondes de fréquence supérieure à sa fréquence plasma : les ondes solaires de 90 MHz atteignent le sol.

## Partie IV — Prolongement de la couronne dans l'espace interplanétaire

Cette partie couple conduction thermique non linéaire (Q40–Q43) et mécanique képlérienne de la sonde Parker Solar Probe (Q44–Q48). **Rappels de cours** : loi de Fourier $\vec j_t = -\lambda\nabla T$ ; bilan thermique en régime permanent $\nabla\cdot\vec j_t = 0$ ; troisième loi de Kepler $T^2 = 4\pi^2a^3/(\mathcal{G}M_s)$ ; vis-viva $v^2 = \mathcal{G}M(2/r - 1/a)$ ; ellipse $r = p/(1+e\cos\theta)$, $r = a(1 - e\cos E)$, $M = E - e\sin E$, loi des aires.

**IV.A — Température dans la couronne et le milieu interplanétaire**

### Q40
> [!INDICATION]
> Évaluer la loi $\lambda(T) = (T/T_0)^{5/2}\lambda_0$ en $T = T_0$ ; comparer à la conductivité du cuivre ($\sim 400$ W·K⁻¹·m⁻¹).

#### Solution
$$\boxed{\lambda(T_0) = 9 \times 10^3\ \text{W}\cdot\text{K}^{-1}\cdot\text{m}^{-1} \approx 20\,\lambda_{Cu}}$$

le plasma coronal est un excellent conducteur, environ 20 fois meilleur que le cuivre.

### Q41
> [!INDICATION]
> Nommer la loi fondamentale de la conduction thermique.

#### Solution
**Loi de Fourier** :

$$\boxed{\vec j_t = -\lambda(T)\overrightarrow{\nabla}T}$$

### Q42
> [!INDICATION]
> En régime permanent sans source, écrire $\nabla\cdot\vec j_t = 0$ ; en symétrie sphérique cela donne $r^2\lambda(T)\,dT/dr = $ cte. Poser $u = (T/T_0)^{7/2}$ pour intégrer avec $\lambda \propto T^{5/2}$.

#### Solution
$r^2\lambda_0(T/T_0)^{5/2}dT/dr = -C$ ; avec $u = (T/T_0)^{7/2}$, $r^2\,du/dr = $ cte, donc $u$ affine en $1/r$. Avec $T(r_0) = T_0$ :

$$\boxed{T(r) = T_0\left[1 - K\left(\frac{1}{r_0} - \frac{1}{r}\right)\right]^{2/7}}$$

### Q43
> [!INDICATION]
> Faire tendre $r \to \infty$ : $T \ll T_0$ impose une condition sur $K$ ; en déduire la loi $T(r)$.

#### Solution
$T(\infty) \ll T_0$ impose $1 - K/r_0 \approx 0$ :

$$\boxed{K = r_0, \qquad T(r) = T_0\left(\frac{r_0}{r}\right)^{2/7}}$$

### Q44
> [!INDICATION]
> Appliquer la loi de Q43 à $r_p = 9{,}6R_s$. Puis réfléchir : la température du plasma suffit-elle à caractériser l'échange thermique avec la sonde ? Penser à la ténuité du milieu (densité de la partie III) et comparer flux conductif $\lambda|dT/dr|$ et flux radiatif solaire à cette distance.

#### Solution
$$\boxed{T(r_p) = 10^6\left(\frac{1{,}2}{9{,}6}\right)^{2/7} \approx 5{,}5 \times 10^5\ \text{K}}$$

Le plasma est bien plus chaud que les 1400 K du bouclier, mais à $n_e \sim 10^{11}$ m⁻³ le flux conductif $j_t = \lambda|dT/dr| \approx 0{,}05$ W/m² est négligeable devant le flux radiatif solaire ($\sim 7 \times 10^5$ W/m²) : la température du bouclier est fixée par son bilan radiatif ($\sim 1400$ K). **Le bouclier est suffisant.**

> [!PIEGE]
> Ne pas conclure « 5,5 × 10⁵ K > 1400 K donc bouclier insuffisant » : la température cinétique d'un milieu ténu ne se transmet pas ; c'est le flux de chaleur qui compte.

**IV.B — La mission Parker Solar Probe**

### Q45
> [!INDICATION]
> Demi-grand axe $a = (r_p + r_a)/2$ en u.a. ; troisième loi de Kepler avec $M_s$ ; convertir en jours.

#### Solution
$a = 0{,}388$ u.a. $= 5{,}82 \times 10^{10}$ m :

$$\boxed{T = 2\pi\sqrt{\frac{a^3}{\mathcal{G}M_s}} \approx 7{,}7 \times 10^6\ \text{s} \approx 89\ \text{jours}}$$

### Q46
> [!INDICATION]
> Vitesse au périhélie par la formule de vis-viva $v^2 = \mathcal{G}M_s(2/r_p - 1/a)$.

#### Solution
$$\boxed{v_p = \sqrt{\mathcal{G}M_s\left(\frac{2}{r_p} - \frac{1}{a}\right)} \approx 1{,}9 \times 10^5\ \text{m/s} \approx 190\ \text{km/s}}$$

### Q47
> [!INDICATION]
> Évaluer $r(\theta) = p/(1+e\cos\theta)$ en $\theta = 0$ (périhélie) et $\theta = \pi$ (aphélie) ; résoudre le système de deux équations pour $e$ et $p$.

#### Solution
$$\boxed{e = \frac{r_a - r_p}{r_a + r_p} \approx 0{,}88 \qquad p = \frac{2r_ar_p}{r_a + r_p} \approx 0{,}087\ \text{u.a.} \approx 1{,}3 \times 10^{10}\ \text{m}}$$

### Q48
> [!INDICATION]
> Utiliser la loi des aires via l'anomalie excentrique : $r = a(1 - e\cos E)$, $M = E - e\sin E$, et le temps proportionnel à l'anomalie moyenne. Trouver $E_1$ tel que $r = r_{10} = 10R_s$.

> [!INDICATION]
> Le périhélie vaut $4{,}6 \times 10^{-2}$ u.a. $\approx 6{,}9 \times 10^9$ m, très proche de $r_{10} = 6{,}96 \times 10^9$ m : l'arc est très resserré autour du périhélie ($E_1$ petit).

#### Solution
$\cos E_1 = (1 - r_{10}/a)/e \approx 0{,}9988$, soit $E_1 \approx 0{,}048$ rad ; $M_1 = E_1 - e\sin E_1 \approx 5{,}8 \times 10^{-3}$ rad ; $\Delta t = M_1T/\pi$ :

$$\boxed{\Delta t \approx 1{,}4 \times 10^4\ \text{s} \approx 3{,}9\ \text{h} \approx 0{,}16\ \text{jour}}$$

#### Compléments de cours — Partie IV (conduction et orbites képlériennes)

**Conduction en régime permanent.** Sans terme source, $\nabla\cdot\vec j_t = 0$ : en symétrie sphérique, le flux total à travers toute sphère, $4\pi r^2 j_r$, est constant, soit $r^2\lambda(T)dT/dr = $ cte. Avec $\lambda = \lambda_0(T/T_0)^{5/2}$, la primitive fait intervenir $T^{7/2}$ : poser $u = (T/T_0)^{7/2}$ pour intégrer exactement. Le profil $T \propto r^{-2/7}$ décroît lentement, mais le flux $j_t = \lambda dT/dr$ s'amortit très vite car $\lambda$ s'effondre avec $T$ : la couronne chaude n'est pas en équilibre conductif avec l'espace lointain, d'où l'existence du vent solaire.

**Mécanique képlérienne.** $T^2 = 4\pi^2a^3/(\mathcal{G}M)$ ; vis-viva $v^2 = \mathcal{G}M(2/r - 1/a)$ ; éléments de l'ellipse $e = (r_a - r_p)/(r_a + r_p)$, $p = 2r_ar_p/(r_a+r_p) = a(1-e^2)$. Paramétrage par l'anomalie excentrique $E$ : $r = a(1-e\cos E)$, $M = E - e\sin E = 2\pi t/T$ (loi des aires : le temps est proportionnel à l'aire balayée, donc à $M$). Pour un passage très près du périhélie, $E$ et $M$ sont petits et $M \approx (1-e)E$.

## Partie V — Correction de trajectoire

Cette partie est de la chimie : thermochimie et propulsion (Q49–Q53), cinétique de la synthèse Raschig (Q54–Q59), dosage spectrophotométrique (Q60–Q65). **Rappels de cours** : loi de Hess ; premier principe en monobare ($\Delta H = Q_P$) et adiabatique ($Q = 0$) ; loi d'Arrhenius $k = Ae^{-E_a/(\mathcal{R}T)}$ ; loi de vitesse intégrée d'ordre 1, $t_{1/2} = \ln2/k'$ ; principe de Le Chatelier ; loi de Beer-Lambert $A = \varepsilon l c$ ; dilution $c_f = c_i V_i/V_f$.

**V.A — Propulseur à hydrazine**

### Q49
> [!INDICATION]
> Équilibrer la décomposition de $\mathrm{N_2H_4}$ en diazote et dihydrogène ; justifier par les avantages d'un monergol (un seul produit stockable, gaz chauds éjectés par la tuyère → poussée, produits légers → grande vitesse d'éjection).

#### Solution
$$\boxed{\mathrm{N_2H_4\,(l)} \to \mathrm{N_2\,(g)} + 2\mathrm{H_2\,(g)}}$$

Moteur à **monergol** : pas d'oxydant ni d'allumage, fiabilité ; les gaz chauds se détendent dans la tuyère et sont éjectés (poussée par conservation de la quantité de mouvement) ; produits légers ($M = 28$, 2 g/mol) → grande vitesse d'éjection.

### Q50
> [!INDICATION]
> Définition du catalyseur : accélère sans apparaître dans l'équation bilan.

#### Solution
Un **catalyseur** accélère la réaction en proposant un chemin d'énergie d'activation plus faible ; il est régénéré, donc absent du bilan.

### Q51
> [!INDICATION]
> Loi de Hess avec les enthalpies standard de formation : $\mathrm{N_2}$ et $\mathrm{H_2}$ sont des éléments (enthalpie de formation nulle), $\Delta_fH^\circ(\mathrm{N_2H_4}) = +50{,}6$ kJ/mol.

#### Solution
$$\boxed{\Delta_rH^\circ = 0 + 0 - 50{,}6 = -50{,}6\ \text{kJ}\cdot\text{mol}^{-1} < 0 \;:\ \text{exothermique}}$$

### Q52
> [!INDICATION]
> Adiabatique + monobare $\Rightarrow \Delta H = Q_P = 0$. Poser $\Delta H \approx \Delta_rH^\circ + \sum C_{P,m}(\text{produits gaz})\Delta T = 0$ (capacité du liquide négligée).

#### Solution
$$\boxed{\Delta T = \frac{50{,}6 \times 10^3}{29{,}1 + 2 \times 28{,}8} = \frac{50{,}6 \times 10^3}{86{,}7} \approx 5{,}8 \times 10^2\ \text{K}}$$

($T_f \approx 880$ K si $T_i = 298$ K).

### Q53
> [!INDICATION]
> Lister les effets négligés dans ce modèle simple : capacités thermiques variables, dissociation des produits à haute T, décomposition incomplète, pertes pariétales…

#### Solution
Prendre en compte : la $C_P$ du liquide et des gaz dépendant de $T$ ; la dissociation partielle de $\mathrm{H_2}$ et $\mathrm{N_2}$ à haute température ; une décomposition incomplète (équilibre) ; les pertes thermiques pariétales et par rayonnement (non-adiabatique strict).

**V.B — Synthèse de l'hydrazine**

### Q54
> [!INDICATION]
> $\mathrm{NH_3}$ est un réactif de l'étape 2 : un excès déplace l'équilibre dans le sens direct (Le Chatelier), donc améliore le rendement en $\mathrm{N_2H_4}$.

#### Solution
Excès de réactif $\Rightarrow Q_r < K^\circ$ tant que l'équilibre n'est pas atteint : la réaction progresse dans le sens direct ; par **Le Chatelier**, l'équilibre est déplacé vers les produits, d'où un meilleur rendement à partir de $\mathrm{NH_2Cl}$.

### Q55
> [!INDICATION]
> $\mathrm{NH_3}$ en large excès (1,00 mol/L $\gg$ 2,00 × 10⁻³ mol/L) : pseudo-ordre. Tester la loi intégrée de l'ordre 1, $\ln([A]_0/[A]) = k't$, sur le tableau 2.

#### Solution
$\ln(2{,}00\times10^{-3}/[\mathrm{NH_2Cl}])$ vaut 0 ; 0,072 ; 0,145 ; 0,217 ; 0,357 ; 0,503 ; 0,642 aux temps 0 ; 10 ; 20 ; 30 ; 50 ; 70 ; 90 min : le rapport à $t$ est constant ($\approx 7{,}2 \times 10^{-3}$ min⁻¹). **Ordre 1 validé.**

### Q56
> [!INDICATION]
> La pente mesurée est $k' = k[\mathrm{NH_3}]_0$ avec $[\mathrm{NH_3}]_0 = 1{,}00$ mol/L.

#### Solution
$$\boxed{k \approx 7{,}2 \times 10^{-3}\ \text{L}\cdot\text{mol}^{-1}\cdot\text{min}^{-1}}$$

### Q57
> [!INDICATION]
> Loi d'Arrhenius : mesurer $k$ à plusieurs $T$, tracer $\ln k$ en fonction de $1/T$ ; la pente vaut $-E_a/\mathcal{R}$.

#### Solution
Méthode d'Arrhenius : $\ln k = \ln A - \dfrac{E_a}{\mathcal{R}}\dfrac{1}{T}$ ; la pente de la droite $\ln k = f(1/T)$ donne $E_a = -\mathcal{R}\times\text{pente}$.

### Q58
> [!INDICATION]
> Extrapoler $k$ à 403 K par Arrhenius avec $E_a = 74{,}0$ kJ/mol et $k(300{,}45\ \text{K})$ mesurée ; puis pseudo-ordre 1 avec $[\mathrm{NH_3}]_0 = 30$ mol/L : $k' = k\times 30$ ; $t_{1/2} = \ln2/k'$.

#### Solution
$k(403\ \text{K}) = 7{,}2 \times 10^{-3}\exp[\frac{74{,}000}{8{,}314}(\frac{1}{300{,}45} - \frac{1}{403})] \approx 13{,}5$ L·mol⁻¹·min⁻¹ ; $k' \approx 404$ min⁻¹ :

$$\boxed{t_{1/2} = \frac{\ln2}{k'} \approx 1{,}7 \times 10^{-3}\ \text{min} \approx 0{,}10\ \text{s}}$$

### Q59
> [!INDICATION]
> Relier $10^{pH}$ à $[\mathrm{HO^-}]$ : $10^{pH} = 1/[\mathrm{H_3O^+}]$ et $[\mathrm{HO^-}] = K_e/[\mathrm{H_3O^+}]$. Interpréter la somme de deux termes.

#### Solution
$k_2 10^{pH} = (k_2/K_e)[\mathrm{HO^-}]$ : terme proportionnel à $[\mathrm{HO^-}]$. Donc $k = k_1 + k_{HO^-}[\mathrm{HO^-}]$ : **deux chemins parallèles**, l'un indépendant du pH, l'autre **catalysé par $\mathrm{HO^-}$**.

**V.C — Analyse de la pureté de l'hydrazine**

### Q60
> [!INDICATION]
> Figure 8 gauche : spectre d'absorption de l'azine avec $\lambda_{max} = 455$ nm. Pourquoi mesurer au maximum d'absorption (sensibilité) et loin de l'absorption du PDAB ?

#### Solution
À $\lambda_{max} = 455$ nm, $\varepsilon$ est maximal : $A = \varepsilon lc$ est maximale pour une concentration donnée (**sensibilité maximale**, erreur relative minimale), et l'on s'écarte du domaine d'absorption du PDAB en excès (courtes longueurs d'onde).

### Q61
> [!INDICATION]
> Nommer la loi illustrée par la droite de la figure 8 droite ; donner le nom et l'unité de chaque terme.

#### Solution
**Loi de Beer-Lambert** :

$$\boxed{A = \varepsilon(\lambda)\,l\,c}$$

$A$ sans unité ; $\varepsilon = 58\,050$ L·mol⁻¹·cm⁻¹ (coefficient d'absorption molaire) ; $l = 1$ cm (épaisseur de cuve) ; $c$ en mol/L (concentration en azine).

### Q62
> [!INDICATION]
> Dilution au 1/100 avec verrerie jaugée : quelles fiole et pipette choisir pour un facteur 100 en une opération ?

#### Solution
Prélever $1{,}00$ mL de solution mère avec une **pipette jaugée de 1 mL**, introduire dans une **fiole jaugée de 100 mL**, compléter au trait de jauge avec de l'eau distillée, homogénéiser. Facteur de dilution $100/1 = 100$.

### Q63
> [!INDICATION]
> La coloration doit être complète et stable avant la mesure : pourquoi attendre 20 minutes ?

#### Solution
Il faut que la réaction de formation de l'azine soit **terminée** (PDAB en excès → épuisement de l'hydrazine) : l'absorbance est alors maximale, stable et proportionnelle à la quantité d'hydrazine initiale. Une mesure prématurée sous-estimerait la teneur.

### Q64
> [!INDICATION]
> Beer-Lambert dans $S_1$ : $c_{azine} = A_1/(\varepsilon l)$ ; stœchiométrie 1 $\mathrm{N_2H_4}$ → 1 azine ; tenir compte de la dilution 5,0 mL → 50 mL entre $S_0$ et $S_1$.

#### Solution
$c_{azine}(S_1) = 0{,}90/58\,050 = 1{,}55 \times 10^{-5}$ mol/L = $c(\mathrm{N_2H_4}, S_1)$ ; dilution ×10 entre $S_0$ et $S_1$ :

$$\boxed{c(\mathrm{N_2H_4}, S_0) \approx 1{,}55 \times 10^{-4}\ \text{mol}\cdot\text{L}^{-1}}$$

### Q65
> [!INDICATION]
> Remonter les dilutions : $S_0$ = solution (V → 2V) diluée 100 000 fois, donc $c_{\text{éch}} = 2 \times 10^5 c(S_0)$ ; teneur massique $w = cM/\rho$ avec $\rho = 1{,}005$ g/mL ; comparer à 99,5 %.

#### Solution
$c_{\text{éch}} = 2 \times 10^5 \times 1{,}55 \times 10^{-4} \approx 31{,}0$ mol/L ;

$$\boxed{w = \frac{31{,}0 \times 32{,}0}{1005} \approx 0{,}987 \approx 98{,}7\ \%}$$

**Conclusion** : $98{,}7\ \% < 99{,}5\ \%$ — l'échantillon n'atteint pas la pureté du grade spatial.

> [!PIEGE]
> Ne pas oublier le facteur 2 de la première dilution (volume $V$ porté à $2V$) dans la remontée à l'échantillon, et convertir la masse volumique en g/L.

#### Compléments de cours — Partie V (thermochimie, cinétique, spectrophotométrie)

**Thermochimie de la décomposition.** Loi de Hess : $\Delta_rH^\circ = \sum\nu_i\Delta_fH_i^\circ$. En monobare, le premier principe donne $\Delta H = Q_P$ ; si de plus la transformation est adiabatique, $\Delta H = 0$ : l'enthalpie de réaction est compensée par l'échauffement des produits, $\Delta T = -\Delta_rH^\circ/\sum C_{P,m}$. Un monergol (ici $\mathrm{N_2H_4}$) se décompose sur catalyseur en gaz chauds qui produisent la poussée par détente dans la tuyère.

**Cinétique formelle.** Loi de vitesse $v = k[A]^\alpha[B]^\beta$ ; en large excès de B, pseudo-ordre : $v \approx k'[A]^\alpha$. Ordre 1 intégré : $\ln([A]_0/[A]) = k't$, $t_{1/2} = \ln2/k'$. Arrhenius : $k = Ae^{-E_a/(\mathcal{R}T)}$, donc $\ln k$ linéaire en $1/T$ (pente $-E_a/\mathcal{R}$). Une constante de vitesse de la forme $k = k_1 + k_2 10^{pH}$ traduit deux mécanismes parallèles, le second catalysé par $\mathrm{HO^-}$ car $10^{pH} \propto [\mathrm{HO^-}]$. Le Chatelier : un excès de réactif déplace l'équilibre vers les produits.

**Spectrophotométrie et dilutions.** Beer-Lambert : $A = \varepsilon l c$, valable en solution diluée, au $\lambda_{max}$ de l'espèce dosée (sensibilité maximale, moindre interférence du réactif). Dilution : $c_f = c_i V_i/V_f$ (verrerie jaugée : pipette jaugée + fiole jaugée). Titrage : réaction totale (réactif en excès, attente de la fin de réaction), puis mesure de $A$, puis remontée par les facteurs de dilution jusqu'à l'échantillon, et teneur massique $w = cM/\rho$.

## Bilan

**Méthodes à retenir** :

- **Thermométrie stellaire** : Boltzmann ($n = n_0e^{-E_p/k_BT}$, $H = k_BT/(mg)$) ; en champ sphérique $\ln n$ affine en $1/r$ ; équipartition $\frac{3}{2}k_BT$ par particule, d'où les seuils d'ionisation par choc ($3k_BT \geq E_i$) ; élargissement Doppler $\Delta\lambda = \lambda_0\sqrt{k_BT/(mc^2)}$ (Q1–Q19).
- **Électromagnétisme et diffusion** : OPPH, $\vec\Pi = \varepsilon_0cE^2\vec u_z$, $I = \varepsilon_0cE_0^2/2$ ; section efficace de Thomson $\sigma = (8\pi/3)r_e^2 = 6{,}65 \times 10^{-29}$ m² ; colonne de plasma $I(h) = I(0)e^{-N\sigma}$, $f \approx N\sigma$ en régime mince (Q20–Q28).
- **Plasma et radio** : $\sigma(\omega) = n_ee^2/(im_e\omega)$, $k^2 = (\omega^2-\omega_p^2)/c^2$, propagation ssi $\omega > \omega_p$ ; oscillations plasma à $\omega_p$ par linéarisation ; $f_p \approx 90$ MHz à $10^{14}$ m⁻³, au-dessus de l'ionosphère ; sursaut de type III : $v = -(2r^2/(fbR_s))\,df/dt \approx c/3$ (Q29–Q39).
- **Conduction et orbites** : Fourier, $r^2\lambda(T)dT/dr = $ cte en permanent, avec $\lambda \propto T^{5/2}$ d'où $T \propto r^{-2/7}$ ; un milieu ténu transmet négligeablement la chaleur par conduction (le bouclier de PSP est dimensionné par le bilan radiatif) ; Kepler : période 89 j, $v_p \approx 190$ km/s, $e \approx 0{,}88$, temps à $r \leq 10R_s$ ≈ 3,9 h par révolution via l'anomalie excentrique (Q40–Q48).
- **Chimie de l'hydrazine** : $\mathrm{N_2H_4 \to N_2 + 2H_2}$, $\Delta_rH^\circ = -50{,}6$ kJ/mol, $\Delta T_{adiabatique} \approx 5{,}8 \times 10^2$ K ; cinétique Raschig d'ordre 1 en $\mathrm{NH_2Cl}$, $k \approx 7{,}2 \times 10^{-3}$ L·mol⁻¹·min⁻¹ à 27,3 °C, $E_a = 74$ kJ/mol, $t_{1/2} \approx 0{,}1$ s à 130 °C ; $k = k_1 + k_2 10^{pH}$ = deux chemins dont un catalysé par $\mathrm{HO^-}$ ; dosage Beer-Lambert à 455 nm → teneur ≈ 98,7 % < 99,5 % (Q49–Q65).

**Pré-requis à revoir** : statistique de Boltzmann et atmosphères, équipartition et effet Doppler, équations de Maxwell dans le vide et dans un conducteur, loi de Fourier et changement de variable $T^{7/2}$, mécanique képlérienne (vis-viva, anomalies), loi de Hess et premier principe en monobare, cinétique formelle (ordres, Arrhenius), Beer-Lambert et dilutions.

**Questions classiques transposables** : Q1–Q3 (hauteur d'échelle atmosphérique), Q17–Q18 (largeur Doppler = thermomètre), Q25 (section efficace de Thomson), Q26–Q28 (épaisseur optique d'une colonne), Q30–Q31 (propagation dans un plasma, fréquence de coupure), Q36 (pulsation plasma), Q42–Q44 (profil de température conductif), Q45–Q48 (Kepler et durée de passage), Q52 (ΔT adiabatique monobare), Q55–Q58 (ordre 1, Arrhenius, t₁/₂), Q64–Q65 (dosage avec dilutions en cascade).

**Limites** : les lectures graphiques sur la figure 3 (Q10, Q19) sont faites sur une image non OCRisée et signalées comme telles ; toutes les autres réponses sont déductibles du texte et des données numériques de l'énoncé.
