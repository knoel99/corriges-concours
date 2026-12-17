# Centrale-Supélec MP — Physique-chimie 1 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Physique-chimie 1 du concours Centrale-Supélec, filière MP, session 2018 (4 h, **calculatrices autorisées**). Le sujet, en **cinq parties et 65 questions**, suit la couronne solaire de sa température (partie I) à son contenu électronique (partie II), à son rayonnement radio (partie III), à son prolongement interplanétaire et à la mission Parker Solar Probe (partie IV), puis à la chimie du propulseur à hydrazine de cette sonde (partie V).

**Découpage et notions mobilisées** :

- **Partie I — Température dans la couronne solaire (Q1–Q19)** : statistique de Boltzmann et atmosphère isotherme (hauteur d'échelle $H = k_BT/(mg_s)$), équilibre hydrostatique en champ sphérique ; énergie de photon et ionisation du fer ; théorème de l'équipartition et chocs ; effet Doppler thermique et élargissement de raie. Notions : gaz parfait, champ de gravitation, loi de Boltzmann, équipartition, effet Doppler.
- **Partie II — Densité d'électrons (Q20–Q28)** : onde électromagnétique plane dans le vide (structure, vecteur de Poynting, intensité), diffusion Thomson par un électron (section efficace $\sigma = (8\pi/3)r_e^2$), bilan de puissance sur une colonne de plasma. Notions : équations de Maxwell, puissance rayonnée de Larmor, Beer-Lambert appliquée à la diffusion.
- **Partie III — Rayonnement radio (Q29–Q39)** : propagation dans un plasma (conductivité complexe de Drude, pulsation plasma, dispersion $k^2 = (\omega^2-\omega_p^2)/c^2$), oscillations plasma (système couplé densité/vitesse/champ), sursaut de type III. Notions : Maxwell dans un conducteur, ondes évanescentes, ionosphère.
- **Partie IV — Milieu interplanétaire et Parker Solar Probe (Q40–Q48)** : loi de Fourier avec $\lambda \propto T^{5/2}$, profil de température en régime permanent ; mécanique képlérienne (troisième loi, énergie mécanique, éléments orbitaux et loi des aires). Notions : conduction thermique, gravitation, ellipse képlérienne.
- **Partie V — Hydrazine (Q49–Q65)** : thermochimie (loi de Hess, $\Delta H = Q_P$ en monobare adiabatique), cinétique formelle (ordre, constante de vitesse, Arrhenius, temps de demi-réaction, catalyse acido-basique), spectrophotométrie (Beer-Lambert, dilutions, titrage). Notions : bilan enthalpique, loi de vitesse, équilibre chimique et Le Chatelier, absorbance.

**Difficulté et gestion du temps** : 4 h pour 65 questions, soit environ 3–4 minutes par question en moyenne — le sujet est long mais très guidé ; les questions de cours (Q8, Q20, Q29, Q41, Q50, Q61…) rapportent vite. **Questions abordables à ne pas manquer** : Q1–Q3 (Boltzmann), Q7 (photon), Q14–Q18 (Doppler, calcul direct), Q21–Q22, Q25–Q28 (Thomson), Q30–Q31, Q36–Q38, Q40, Q45–Q47 (Kepler), Q49–Q52 (chimie rapide), Q55–Q56, Q60–Q65 (Beer-Lambert et dilutions). Les questions plus délicates (Q42, Q48, Q58) demandent une mise en équation soignée mais restent guidées.

**Mode d'emploi de ce guidé** : pour chaque question, chercher seul d'abord, lire la première indication en cas de blocage, réessayer, puis lire la seconde indication si besoin, et seulement ensuite déplier la solution. Les indications orientent (théorème, changement de variable, ordre de grandeur) mais ne donnent jamais le résultat. Les blocs « Méthode » et « Piège » signalent le réflexe réutilisable et l'erreur classique de la question.

**Données numériques** — Les constantes figurent en fin d'énoncé. Les ordres de grandeur utilisés pour l'ionosphère (Q38) et pour le cuivre (Q40) sont des repères de cours.


## Partie I — Température dans la couronne solaire

Cette partie enchaîne trois « thermomètres » de la couronne : le profil de densité de l'atmosphère (Q1–Q6), l'ionisation du fer (Q7–Q12) et la largeur Doppler des raies (Q13–Q19). **Rappels de cours** : statistique de Boltzmann $n \propto e^{-E_p/(k_BT)}$ ; gaz parfait $p = nk_BT$ ; équilibre hydrostatique $dp/dr = -\rho g$ ; théorème de l'équipartition $\frac{1}{2}m\langle v^2\rangle = \frac{3}{2}k_BT$ ; effet Doppler $\nu \approx (1 - \vec v\cdot\vec u/c)\nu_0$ ; énergie d'un photon $hc/\lambda$.

### I.A — Une atmosphère très étendue

### Q1
> [!INDICATION]
> Reconnaître une distribution de Boltzmann : l'énoncé donne la forme $n_1(z) = n_0\exp(-E_p(z)/(k_BT))$. Il suffit d'exprimer l'énergie potentielle de la pesanteur uniforme.

> [!INDICATION]
> Choisir l'origine de l'énergie potentielle à la base de la couronne, puis identifier le coefficient de $z$ dans l'exposant.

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
Par symétrie sphérique, le champ est radial et de norme constante sur la sphère de rayon $r$. Celle-ci contient la masse $M_s$. Le théorème de Gauss pour la gravitation donne $-4\pi r^2 g(r)=-4\pi\mathcal G M_s$, d'où

$$\boxed{g(r) = \frac{\mathcal{G}M_s}{r^2} = g_s\left(\frac{R_s}{r}\right)^2}$$

### Q5
> [!INDICATION]
> Combiner gaz parfait isotherme ($p = nk_BT$, $\rho = mn$) et équilibre hydrostatique $dp/dr = -\rho g(r)$ pour obtenir une équation différentielle sur $n(r)$ ; l'intégrer entre $R_s$ et $r$.

> [!INDICATION]
> Utiliser la hauteur d'échelle de Q1 pour simplifier le résultat. Vérifier la valeur à la surface et le signe de la dérivée.

#### Solution
$k_BT\,dn/dr = -m n g_s R_s^2/r^2$, donc $dn/n = -(R_s^2/H)\,dr/r^2$. Par intégration :

$$\boxed{n_2(r) = n'_0\exp\left[-\frac{R_s}{H}\left(1 - \frac{R_s}{r}\right)\right]}$$

> [!METHODE]
> En champ sphérique, $\ln n$ est affine en $1/r$ (et non en $r$) : c'est le test du modèle sur les données de Q6.

### Q6
> [!INDICATION]
> Choisir une abscisse sans dimension pour laquelle la pente vaut $R_s/H$. Vérifier l'alignement des cinq points du tableau 1 avant d'en déduire $T$.

#### Solution
Le plasma d'hydrogène vérifie $n_e = n_2/2$. D'après Q5, pour $x=R_s/r$, la grandeur $y=\ln(n_e/n_{\mathrm{ref}})$ est affine en $x$, de pente $R_s/H$. On prend $n_{\mathrm{ref}}=10^{13}\ \mathrm{m}^{-3}$.

Les deux points extrêmes du tableau 1 donnent

$$\frac{R_s}{H}\approx\frac{\ln(35/3)}{1/1{,}1-1/1{,}5}\approx 10{,}1.$$

Sur les cinq points, la régression linéaire donne $y\simeq 10{,}38x-5{,}79$ avec un coefficient de détermination $R^2\simeq 0{,}993$. Le modèle décrit donc bien la décroissance sur l'intervalle étudié. La pente ajustée donne $H\simeq 6{,}71\times10^7\ \mathrm{m}$, d'où

$$\boxed{T = \frac{m g_s H}{k_B} \approx 1{,}1 \times 10^6\ \text{K}}$$

### I.B — Présence de fer hautement ionisé

### Q7
> [!INDICATION]
> Comparer l'énergie d'un photon à l'énergie d'ionisation après conversion des électronvolts en joules.

#### Solution
Le photon doit apporter au moins $E_1$, donc $hc/\lambda\geq E_1$. Comme $E_1=355\times1{,}602\times10^{-19}\ \mathrm J$, il vient

$$\boxed{\lambda \leq \frac{hc}{E_1} = \frac{6{,}626 \times 10^{-34} \times 2{,}998 \times 10^8}{355 \times 1{,}602 \times 10^{-19}} \approx 3{,}5\ \text{nm}}$$

Le seuil se situe dans le domaine des **rayons X mous**.

### Q8
> [!INDICATION]
> Énergie cinétique moyenne d'un gaz : théorème de l'équipartition, 3 degrés de liberté de translation.

#### Solution
$$\boxed{\langle E_c\rangle = \frac{3}{2}k_BT}$$

### Q9
> [!INDICATION]
> L'équipartition donne-t-elle des énergies cinétiques moyennes différentes pour l'électron et l'ion ? Appliquer ensuite le critère de l'énoncé.

#### Solution
Les deux particules ont la même énergie cinétique moyenne (Q8). Le critère proposé dans l'énoncé s'écrit $3k_BT> E_1$, d'où

$$\boxed{T > \frac{E_1}{3k_B} \approx 1{,}4 \times 10^6\ \text{K}}$$

### Q10
> [!INDICATION]
> Sur la figure 3, chaque courbe de fraction massique d'un ion passe par un maximum ; lire l'abscisse (log T) de ce maximum pour FeXII (image à 19,5 nm) puis pour FeXV (image à 28,4 nm), et convertir en T.

#### Solution
On estime la température des régions les plus émissives par celle où la fraction massique de l'ion est maximale. On lit sur la figure 3 l'abscisse $\log_{10}(T/\mathrm{K})$ de chaque maximum, puis on identifie les images grâce à la légende de la figure 4.

- À droite, à $19{,}5\ \mathrm{nm}$, le maximum de FeXII se situe vers $6{,}20$.

$$\boxed{T_{\mathrm{FeXII}}\simeq 10^{6{,}20}\ \mathrm{K}\simeq 1{,}6\times10^6\ \mathrm{K}}$$

- À gauche, à $28{,}4\ \mathrm{nm}$, le maximum de FeXV se situe vers $6{,}35$.

$$\boxed{T_{\mathrm{FeXV}}\simeq 10^{6{,}35}\ \mathrm{K}\simeq 2{,}2\times10^6\ \mathrm{K}}$$

### Q11
> [!INDICATION]
> Comparer les positions et les largeurs des différentes courbes de la figure 3.

#### Solution
Chaque état d'ionisation n'est abondant que dans une **plage étroite de température** : chaque raie est un **thermomètre** de sa région d'émission. Observer plusieurs ions permet de **cartographier la structure thermique** de la couronne (régions actives plus chaudes, couronne calme).

### Q12
> [!INDICATION]
> Comparer $k_BT$ à l'énergie d'ionisation de l'hydrogène, puis compter les électrons qui restent sur FeXIV.

#### Solution
À $10^6\ \mathrm{K}$, $k_BT\simeq 86\ \mathrm{eV}$ dépasse largement l'énergie d'ionisation de l'hydrogène ($13{,}6\ \mathrm{eV}$). L'hydrogène est presque entièrement ionisé. Les protons, dépourvus d'électron lié, ne produisent pas de raies de transition électronique.

Le fer ($Z=26$) conserve des électrons liés même après treize ionisations. Les chocs électroniques peuvent exciter ces ions, dont la désexcitation produit des raies visibles malgré la faible abondance du fer. Par exemple, l'énergie du photon de la raie verte vaut $hc/(530{,}3\ \mathrm{nm})\simeq 2{,}34\ \mathrm{eV}$.

### I.C — Des raies d'émission très larges

### Q13
> [!INDICATION]
> Une raie élargie par le mouvement aléatoire des émetteurs porte un nom classique.

#### Solution
C'est l'**effet Doppler thermique** (élargissement Doppler thermique de la raie).

### Q14
> [!INDICATION]
> Isoler le décalage de fréquence dans la relation donnée. Dans quel ordre faut-il prendre le carré et la moyenne ?

#### Solution
Au premier ordre, $\nu-\nu_0\simeq-(\nu_0/c)(\vec v\cdot\vec u)$. En prenant la moyenne des carrés sur les ions, puis la racine carrée, on obtient

$$\boxed{\Delta\nu = \sqrt{\langle(\nu-\nu_0)^2\rangle_i} = \frac{\nu_0}{c}\sqrt{\langle(\vec v\cdot\vec u)^2\rangle_i}}$$

### Q15
> [!INDICATION]
> Appliquer l'équipartition aux trois degrés de liberté de translation d'un ion.

#### Solution
Comme pour l'électron de Q8, $\tfrac12 m_{Fe}\langle v^2\rangle_i=\tfrac32 k_BT$. On en déduit

$$\boxed{\langle v^2\rangle_i = \frac{3k_BT}{m_{Fe}}}$$

### Q16
> [!INDICATION]
> Choisir un axe du repère selon $\vec u$. Que dit l'isotropie des moyennes des carrés des trois composantes ?

#### Solution
Les trois composantes ont le même carré moyen et la somme de ces carrés moyens vaut $\langle v^2\rangle_i$. En prenant le premier axe selon $\vec u$, il vient

$$\boxed{\langle(\vec v\cdot\vec u)^2\rangle_i = \frac{\langle v^2\rangle_i}{3}}$$

### Q17
> [!INDICATION]
> Combiner Q14 à Q16 pour la fréquence. Pour passer à la longueur d'onde, linéariser $\lambda=c/\nu$ au voisinage de $\nu_0$.

#### Solution
La projection étudiée en Q16 a pour carré moyen $k_BT/m_{Fe}$ d'après Q15. La relation de Q14 donne

$$\boxed{\Delta\nu = \frac{\nu_0}{c}\sqrt{\frac{k_BT}{m_{Fe}}}}$$

Pour une raie étroite, $\lambda-\lambda_0\simeq -(c/\nu_0^2)(\nu-\nu_0)$. Le passage aux écarts quadratiques donne $\Delta\lambda\simeq(c/\nu_0^2)\Delta\nu$, donc

$$\boxed{\Delta\lambda = \lambda_0\sqrt{\frac{k_BT}{m_{Fe}c^2}}}$$

> [!METHODE]
> La largeur relative $\Delta\lambda/\lambda_0$ mesure la vitesse quadratique moyenne **projetée sur la ligne de visée**, divisée par $c$.

### Q18
> [!INDICATION]
> Isoler $T$ dans la relation de Q17. Convertir la masse molaire du fer en masse d'un ion, en kilogrammes.

#### Solution
En négligeant la masse des électrons perdus, $m_{Fe}\simeq M_{Fe}/\mathcal N_A=\dfrac{55{,}8\times10^{-3}}{6{,}02\times10^{23}}\ \mathrm{kg}\simeq 9{,}27\times10^{-26}\ \mathrm{kg}$. La relation de Q17 donne $T=(m_{Fe}c^2/k_B)(\Delta\lambda/\lambda_0)^2$.

$$\boxed{T = \frac{9{,}27 \times 10^{-26} \times (2{,}998 \times 10^8)^2}{1{,}381 \times 10^{-23}} \times \left(\frac{0{,}03}{530{,}3}\right)^2 \approx 1{,}9 \times 10^6\ \text{K}}$$

### Q19
> [!INDICATION]
> Convertir le résultat de Q18 en log T et le comparer à l'abscisse du maximum de la courbe FeXIV sur la figure 3.

#### Solution
La valeur non arrondie de Q18 donne $\log_{10}(T/\mathrm{K})\simeq 6{,}29$. Le maximum de la courbe de FeXIV se situe vers $6{,}30$ sur la figure 3. La température déduite de la largeur de la raie verte est donc **cohérente** avec celle où FeXIV est le plus abondant.

#### Compléments de cours — Partie I (thermométrie de la couronne)

**Atmosphère isotherme.** En champ uniforme, $n(z) = n_0 e^{-mgz/(k_BT)}$ : profil exponentiel de hauteur d'échelle $H = k_BT/(mg)$. En champ sphérique $g(r) = GM/r^2$, l'intégration de l'équilibre hydrostatique donne $\ln n$ affine en $1/r$ ; aux grandes distances $n \to n'_0 e^{-R_s/H}$ (valeur finie, non nulle).

La masse moyenne par particule d'un plasma d'hydrogène totalement ionisé est $(m_p+m_e)/2 \approx m_p/2$ : compter les particules, pas les atomes.

**Ionisation et rayonnement.** L'ionisation par un photon est possible si $hc/\lambda\geq E_i$. En Q9, la somme des énergies cinétiques moyennes des deux partenaires vaut $3k_BT$. L'énoncé l'utilise pour estimer un seuil de température. L'énergie disponible dans un choc particulier dépend des vitesses relatives.

Dans la couronne à $10^6\ \mathrm K$, l'hydrogène est presque entièrement ionisé. Les ions du fer conservent des électrons liés et émettent des raies intenses après excitation par chocs.

**Élargissement Doppler thermique.** La formule Doppler non relativiste $\nu \approx (1 - (\vec v\cdot\vec u)/c)\nu_0$ appliquée à une distribution isotrope de vitesses donne $\Delta\nu = (\nu_0/c)\sqrt{\langle v^2\rangle/3} = \nu_0\sqrt{k_BT/(mc^2)}$, et en longueur d'onde $\Delta\lambda = \lambda_0\sqrt{k_BT/(mc^2)}$. La largeur d'une raie mesure donc directement la température cinétique des émetteurs.

## Partie II — Densité volumique d'électrons dans la couronne solaire

Cette partie établit la section efficace de diffusion Thomson (Q20–Q25) puis l'atténuation d'un faisceau à travers une colonne de plasma (Q26–Q28). **Rappels de cours** : structure de l'onde plane dans le vide ($\vec B = \vec u_z\wedge\vec E/c$, $E = cB$, $\omega = ck$) ; vecteur de Poynting $\vec\Pi = \vec E\wedge\vec B/\mu_0$ ; intensité $I = \langle\Pi\rangle$.

L'énoncé donne la formule de Larmor $P = e^2a^2/(6\pi\varepsilon_0c^3)$. On note le rayon classique de l'électron $r_e = e^2/(4\pi\varepsilon_0m_ec^2)$.

### II.A — Intensité d'une onde plane progressive harmonique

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
Comme $\vec E$ est perpendiculaire à $\vec u_z$, le produit $\vec E\wedge(\vec u_z\wedge\vec E)$ vaut $E^2\vec u_z$. Ainsi

$$\boxed{\vec\Pi=\frac{\vec E\wedge\vec B}{\mu_0}=\varepsilon_0 c E^2\,\vec u_z}$$

### Q22
> [!INDICATION]
> Intensité = moyenne temporelle de la norme de $\vec\Pi$ ; pour un cosinus, $\langle\cos^2\rangle = 1/2$.

#### Solution
D'après Q21, l'intensité vaut

$$\boxed{I = \langle \vec{\Pi}\cdot\vec u_z\rangle = \varepsilon_0 c \langle E^2\rangle}$$

Pour une onde harmonique, chaque composante a pour carré moyen la moitié du carré de son amplitude. En posant $E_0^2=E_{0x}^2+E_{0y}^2$, on a donc

$$\boxed{I = \frac{1}{2}\varepsilon_0 c E_0^2}$$

### II.B — Diffusion par les électrons de la couronne K

### Q23
> [!INDICATION]
> Comparer les deux termes de la force de Lorentz. Estimer la vitesse d'un électron à partir de la température obtenue en partie I.

#### Solution
La force magnétique a une norme au plus égale à $evB$. Comme $B=E/c$, elle est négligeable devant $eE$ si **$v\ll c$**.

Pour un électron de la couronne à $T\sim10^6\ \mathrm K$, l'équipartition donne une vitesse quadratique moyenne

$$v_{\mathrm{th}}=\sqrt{\frac{3k_BT}{m_e}}\simeq 6{,}7\times10^6\ \mathrm{m\,s^{-1}}\simeq 0{,}022\,c.$$

La condition est donc satisfaite pour les vitesses thermiques typiques, en supposant que l'onde ne perturbe que faiblement le mouvement.

> [!PIEGE]
> La force magnétique dépend de la vitesse totale de l'électron. L'agitation thermique contribue à cette vitesse même en l'absence d'onde.

### Q24
> [!INDICATION]
> Repérer la coordonnée qui intervient dans la phase de l'onde, puis estimer sa variation pendant une période.

#### Solution
La phase de l'onde dépend de la position par $-kz$. Pendant une période $\mathcal T=2\pi/\omega=\lambda/c$, le déplacement longitudinal doit donc vérifier $k|\Delta z|\ll1$.

Avec $|v_z|$ de l'ordre de $\sqrt{k_BT/m_e}$ par équipartition, à $10^6\ \mathrm K$ on trouve

$$k|\Delta z|\simeq k|v_z|\mathcal T=\frac{2\pi|v_z|}{c}\sim 0{,}08.$$

On peut donc négliger la variation spatiale du champ sur une période et conserver sa seule dépendance harmonique en temps.

### Q25
> [!INDICATION]
> Vérifier d'abord la dimension de $\sigma = \langle P\rangle/I$.

> [!INDICATION]
> Exprimer le carré moyen de l'accélération à l'aide du champ, puis comparer la puissance moyenne rayonnée à l'intensité de Q22.

#### Solution
Le rapport d'une puissance à une puissance surfacique s'exprime en $\mathrm{W}/(\mathrm{W\,m^{-2}})=\mathrm{m^2}$. Il a bien la dimension d'une section.

En négligeant la force magnétique, $m_e\vec a=-e\vec E$. On a donc $\langle a^2\rangle=(e/m_e)^2\langle E^2\rangle$. La puissance donnée dans l'énoncé a pour moyenne

$$\langle P\rangle = \frac{e^4}{6\pi\varepsilon_0 c^3 m_e^2}\langle E^2\rangle.$$

En divisant par $I=\varepsilon_0 c\langle E^2\rangle$ (Q22), on obtient

$$\boxed{\sigma = \frac{e^4}{6\pi\varepsilon_0^2 m_e^2 c^4} \simeq 6{,}65\times10^{-29}\ \mathrm{m}^2}$$

Cette section efficace de diffusion Thomson, indépendante de la fréquence, vaut aussi $(8\pi/3)r_e^2$, où $r_e=e^2/(4\pi\varepsilon_0m_ec^2)\simeq 2{,}82\times10^{-15}\ \mathrm{m}$.

### II.C — Contenu électronique de la couronne

### Q26
> [!INDICATION]
> Faire un bilan de puissance sur une tranche de hauteur $dz$. Combien d'électrons soustraient de la puissance au faisceau dans cette tranche ?

#### Solution
Les $n_e(z)S\,dz$ électrons de la tranche diffusent chacun une puissance moyenne $\sigma I(z)$. La variation de puissance dans le faisceau direct est donc $S\,dI=-\sigma I(z)n_e(z)S\,dz$. En divisant par $SI(z)$, il vient

$$\frac{dI}{I}=-\sigma n_e(z)\,dz.$$

En intégrant entre $0$ et $h$ et en notant $N=\int_0^h n_e(z)\,dz$, on trouve

$$\boxed{I(h) = I(0)\exp\left(-\sigma\int_0^h n_e(z)\,dz\right) = e^{-N\sigma} I(0)}$$

### Q27
> [!INDICATION]
> Développer l'exponentielle au premier ordre quand $N\sigma \ll 1$ ; la fraction diffusée est $f = 1 - I(h)/I(0)$.

#### Solution
D'après Q26, la fraction diffusée vaut $f=1-I(h)/I(0)=1-e^{-N\sigma}$. Le développement au premier ordre en $N\sigma\ll1$ donne

$$\boxed{f \approx N\sigma}$$

### Q28
> [!INDICATION]
> Utiliser l'approximation obtenue en Q27. Quelle longueur de colonne correspond à la région considérée ?

#### Solution
On assimile le trajet de la lumière à une traversée radiale de longueur $h=0{,}6R_s\simeq4{,}18\times10^8\ \mathrm m$. D'après Q27, le contenu électronique est

$$N\simeq\frac{f}{\sigma}=\frac{10^{-6}}{6{,}65\times10^{-29}}\ \mathrm{m}^{-2}\simeq1{,}50\times10^{22}\ \mathrm{m}^{-2}.$$

La moyenne le long de ce trajet vaut donc

$$\boxed{\bar n_e = \frac{N}{h} \approx 3{,}6 \times 10^{13}\ \text{m}^{-3}}$$

L'ordre de grandeur correspond à celui des densités de la partie haute du tableau 1.

#### Compléments de cours — Partie II (diffusion Thomson et contenu électronique)

**Onde plane dans le vide.** $\vec E$, $\vec B$ transverses, $\vec B = (\vec u_z\wedge\vec E)/c$, $E = cB$, en phase ; $\vec\Pi = \varepsilon_0 c E^2\vec u_z$.

Pour une onde harmonique, $I = \frac{1}{2}\varepsilon_0 c E_0^2$. L'énergie volumique moyenne est $u = I/c$.

**Mouvement d'un électron dans l'onde.** Deux approximations classiques : (1) force magnétique négligeable si $v \ll c$ ; (2) champ pratiquement uniforme si le déplacement longitudinal modifie peu la phase pendant une période.

En polarisation rectiligne selon $x$, l'équation $m_e\ddot x = -eE$ donne une oscillation forcée d'amplitude $x_0=eE_0/(m_e\omega^2)$ et d'accélération maximale $a_0 = eE_0/m_e$.

La puissance rayonnée (formule de Larmor) $P = e^2a^2/(6\pi\varepsilon_0c^3)$ a pour moyenne $\langle P\rangle = e^2a_0^2/(12\pi\varepsilon_0c^3)$ ; divisée par $I$, elle donne la section efficace de Thomson $\sigma_T = (8\pi/3)r_e^2 = 6{,}65 \times 10^{-29}$ m², très petite devant une section atomique.

**Atténuation par une colonne.** Chaque électron diffuse indépendamment : $dI/I = -\sigma n_e dz$, d'où $I(h) = I(0)e^{-N\sigma}$ avec le contenu électronique $N = \int n_e dz$ (en m⁻²). En régime optiquement mince ($N\sigma \ll 1$), la fraction diffusée est $f \approx N\sigma$ : la couronne diffuse une fraction $\sim 10^{-6}$ de la lumière solaire, ce qui permet de la voir en lumière blanche pendant les éclipses.

## Partie III — Rayonnement radio de la couronne solaire

Cette partie passe du modèle de conductivité du plasma (Q29–Q31) aux oscillations propres du plasma (Q32–Q36) puis au sursaut radio de type III (Q37–Q39). **Rappels de cours** : modèle de Drude sans collisions, $\sigma = n_ee^2/(im_e\omega)$ ; Maxwell-Ampère avec courant de conduction ; équation de Maxwell-Gauss $\nabla\cdot\vec E = \rho/\varepsilon_0$ ; conservation de la charge $\partial\rho/\partial t + \nabla\cdot\vec j = 0$ ; pulsation plasma $\omega_p^2 = n_ee^2/(\varepsilon_0m_e)$ ; ionosphère ($f_p \sim 10$ MHz).

### III.A — Propagation dans un plasma

### Q29
> [!INDICATION]
> Écrire le PFD d'un électron libre en régime harmonique, avec un terme de collision négligeable ($\omega\tau \gg 1$) ; en déduire $\vec j = -n_ee\vec v$ puis $\sigma(\omega)$.

#### Solution
On suppose le plasma localement neutre et homogène à l'échelle de l'onde. Les protons, beaucoup plus massifs que les électrons, sont considérés comme immobiles. On néglige les effets de pression, la force magnétique pour des électrons non relativistes et les collisions si leur intervalle moyen $\tau$ vérifie $\omega\tau\gg1$.

Au premier ordre en régime harmonique $e^{i\omega t}$, la dynamique donne $im_e\omega\vec v=-e\vec E$. En reportant dans $\vec j=-n_e e\vec v$, on identifie la conductivité

$$\boxed{\sigma(\omega) = \frac{n_ee^2}{im_e\omega}}$$

### Q30
> [!INDICATION]
> Partir de Maxwell-Ampère avec $\vec j = \sigma\vec E$ et de Maxwell-Faraday pour une OPPH $e^{i(\omega t - kx)}$ ; éliminer $\vec B$ pour obtenir $k^2$.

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
> [!INDICATION]
> La propagation exige $k$ réel ; discuter le signe de $\omega^2 - \omega_p^2$ et la nature de l'onde sinon.

#### Solution
Pour une onde progressive, $k$ doit être réel et non nul. D'après Q30, cela équivaut à **$\omega>\omega_p$**.

Si $\omega<\omega_p$, le nombre d'onde est imaginaire pur. Dans un plasma occupant $x>0$, avec la convention $e^{i(\omega t-kx)}$, on retient $k=-i\kappa$ où $\kappa=\sqrt{\omega_p^2-\omega^2}/c>0$. L'amplitude décroît en $e^{-\kappa x}$ dans le plasma. L'onde est **évanescente**.

À la coupure $\omega=\omega_p$, $k=0$. Le champ harmonique est uniforme dans l'espace, sans propagation.

### III.B — Oscillations plasma

### Q32
> [!INDICATION]
> Densité de charge = somme des charges des protons (fixes, $+e$, densité $n_0$) et des électrons ($-e$, densité $n_e$).

#### Solution
$$\boxed{\rho(x,t) = e(n_0 - n_e(x,t))}$$

### Q33
> [!INDICATION]
> Équation locale de conservation de la charge avec $\vec j = -en_e v_e\vec u_x$ ; les termes en $n_0$ constant disparaissent.

#### Solution
Les protons sont fixes. Avec $j_x=-en_ev_e$ et $\rho=e(n_0-n_e)$, l'équation $\partial\rho/\partial t+\partial j_x/\partial x=0$ donne, après division par $-e$,

$$\boxed{\frac{\partial n_e}{\partial t} + \frac{\partial(n_ev_e)}{\partial x} = 0}$$

### Q34
> [!INDICATION]
> Comment se simplifie la divergence d'un champ dirigé selon $\vec u_x$ et dépendant seulement de $x$ et $t$ ?

#### Solution
Ici $\nabla\cdot\vec E=\partial E_x/\partial x$. La loi de Maxwell-Gauss et la densité de charge de Q32 donnent

$$\boxed{\frac{\partial E_x}{\partial x} = \frac{e(n_0 - n_e(x,t))}{\varepsilon_0}}$$

### Q35
> [!INDICATION]
> Identifier la force sur un électron et utiliser l'approximation linéaire donnée pour l'accélération.

#### Solution
La force électrique sur un électron vaut $-e\vec E$. La deuxième loi de Newton donne $m_e\,dv_e/dt=-eE$. En appliquant l'approximation de l'énoncé, il vient

$$\boxed{m_e\frac{\partial v_e}{\partial t} = -eE \qquad \text{(III.3)}}$$

### Q36
> [!INDICATION]
> Injecter les trois formes complexes dans (III.1), (III.2), (III.3) : trois équations à trois inconnues $N$, $V$, $E_0$ ; la condition d'existence d'une solution non triviale fixe $\omega$.

#### Solution
$i\omega N - ikn_0V = 0$, $-ikE_0 = -eN/\varepsilon_0$, $i\omega m_eV = -eE_0$.

Pour une onde de densité non triviale ($N\ne0$), les deux dernières équations donnent $k\omega m_e V=e^2N/\varepsilon_0$. En remplaçant $kV$ par $\omega N/n_0$ d'après la première et en simplifiant par $N$, on obtient

$$\boxed{\omega^2 = \frac{n_0e^2}{m_e\varepsilon_0} = \omega_p^2}$$

> [!METHODE]
> Oscillation plasma : linéariser autour de l'équilibre neutre ($n_e = n_0$), chercher des OPPH, et le déterminant du système linéaire doit s'annuler — d'où la pulsation propre $\omega_p$, indépendante de $k$.

### III.C — Sursaut radio

### Q37
> [!INDICATION]
> Le rayonnement accompagnant les oscillations plasma est émis à $\omega_p$ : calculer $f_p = \omega_p/(2\pi)$ pour $n_0 = 10^{14}$ m⁻³.

#### Solution
$$\boxed{f_p = \frac{1}{2\pi}\sqrt{\frac{n_0e^2}{m_e\varepsilon_0}} \approx 9{,}0 \times 10^7\ \text{Hz} \approx 90\ \text{MHz}}$$

### Q38
> [!INDICATION]
> Distinguer la sortie de la couronne et la traversée de l'ionosphère. Comment la coupure varie-t-elle quand la densité décroît ? Pour l'ionosphère, prendre $n_e\sim10^{12}\ \mathrm{m}^{-3}$.

#### Solution
**Trajet jusqu'à la Terre.** À l'émission, la fréquence est à la coupure locale. Vers l'extérieur de la couronne, la densité électronique décroît et la fréquence plasma, proportionnelle à $\sqrt{n_e}$, diminue. Dès que $n_e<10^{14}\ \mathrm{m}^{-3}$, les $90\ \mathrm{MHz}$ de Q37 dépassent la coupure. L'onde peut donc atteindre l'atmosphère terrestre si elle ne rencontre pas de couche plus dense sur le trajet.

**Traversée de l'atmosphère.** Pour une densité électronique maximale de l'ionosphère de l'ordre de $10^{12}\ \mathrm{m}^{-3}$, la fréquence plasma est de l'ordre de $9\ \mathrm{MHz}$. Elle est bien inférieure à $90\ \mathrm{MHz}$. L'onde peut donc aussi **atteindre le sol**.

### Q39
> [!INDICATION]
> La fréquence du sursaut suit la fréquence plasma locale : $f^2 = K n_e$ avec $K = e^2/(4\pi^2\varepsilon_0m_e)$ ; dériver par rapport au temps en faisant intervenir $dr/dt = v$ et $dn_e/dr = -n_e bR_s/r^2$.

> [!INDICATION]
> Convertir les fréquences extrêmes (120 et 75 MHz) en rayons $r$ via $n_e = f^2/K = N_1e^{bR_s/r}$, puis $v \approx \Delta r/\Delta t$.

#### Solution
D'après Q37, $f^2=Kn_e$ avec $K=e^2/(4\pi^2\varepsilon_0m_e)\simeq80{,}6\ \mathrm{Hz^2\,m^3}$. En dérivant le long de la trajectoire radiale, $2f\,df/dt=-v f^2 bR_s/r^2$, donc

$$v = -\frac{2r^2}{fbR_s}\frac{df}{dt}$$

Pour la vitesse moyenne, on utilise directement $r(f)=bR_s/\ln[f^2/(KN_1)]$. Les fréquences de $120$ et $75\ \mathrm{MHz}$ correspondent respectivement à $1{,}19R_s$ et $1{,}34R_s$. Il vient

$$\boxed{v \approx \frac{0{,}15R_s}{1\ \text{s}} \approx 1{,}0 \times 10^8\ \text{m/s} \approx \frac{c}{3}}$$

Cette vitesse radiale moyenne, de l'ordre du tiers de la vitesse de la lumière, dépasse de loin la vitesse thermique des électrons de la couronne (Q23). L'approximation $v\ll c$ devient discutable pour ces particules. Cette vitesse est compatible avec un faisceau d'électrons très énergétiques. La seule dérive de fréquence ne détermine pas la nature des particules.

#### Compléments de cours — Partie III (plasma et ondes radio)

**Conductivité d'un plasma.** Modèle de Drude : $m_e\,d\vec v/dt = -e\vec E - m_e\vec v/\tau$. En régime harmonique, $\vec j = \sigma\vec E$ avec $\sigma = \dfrac{n_ee^2\tau/m_e}{1 + i\omega\tau}$ ; si $\omega\tau \gg 1$ (collisions négligeables), $\sigma \approx n_ee^2/(im_e\omega)$, imaginaire pure.

Dans cette limite, les équations de Maxwell donnent $k^2 = (\omega^2 - \omega_p^2)/c^2$. Il y a propagation au-dessus de la coupure, évanescence en dessous et $k=0$ à la coupure.

**Oscillations plasma.** En linéarisant les équations couplées (conservation de la charge, Maxwell-Gauss, PFD électronique) autour de $n_e = n_0$, $v_e = 0$, $E = 0$, les OPPH ne sont possibles qu'à $\omega = \omega_p$ : oscillation propre du gaz d'électrons autour des protons fixes, indépendante de $k$.

Le rayonnement associé (sursaut radio) est émis à $f_p$, qui décroît avec l'altitude car $n_e$ décroît.

**Sursaut de type III.** Des électrons rapides ($v \sim c/3$) traversant la couronne excitent localement des oscillations plasma ; la fréquence observée dérive de 120 vers 75 MHz quand les électrons s'éloignent. De $f^2 \propto n_e(r)$ et $dn_e/dr = -n_e bR_s/r^2$, on tire $v = -(2r^2/(fbR_s))\,df/dt$. L'ionosphère terrestre ($f_p \lesssim 10$ MHz) laisse passer les ondes de fréquence supérieure à sa fréquence plasma : les ondes solaires de 90 MHz atteignent le sol.

## Partie IV — Prolongement de la couronne dans l'espace interplanétaire

Cette partie couple conduction thermique non linéaire (Q40–Q43) et mécanique képlérienne de la sonde Parker Solar Probe (Q44–Q48). **Rappels de cours** : loi de Fourier $\vec j_t = -\lambda\nabla T$ ; bilan thermique en régime permanent $\nabla\cdot\vec j_t = 0$ ; troisième loi de Kepler $T^2 = 4\pi^2a^3/(\mathcal{G}M_s)$. Pour l'orbite, on utilise l'énergie mécanique, la loi des aires et l'équation polaire de l'ellipse fournie par le sujet.

### IV.A — Température dans la couronne solaire et dans le milieu interplanétaire

### Q40
> [!INDICATION]
> Évaluer la loi $\lambda(T) = (T/T_0)^{5/2}\lambda_0$ en $T = T_0$ ; comparer à la conductivité du cuivre ($\sim 400$ W·K⁻¹·m⁻¹).

#### Solution
$$\boxed{\lambda(T_0) = 9 \times 10^3\ \text{W}\cdot\text{K}^{-1}\cdot\text{m}^{-1} \approx 20\,\lambda_{Cu}}$$

Pour le cuivre, $\lambda_{\mathrm{Cu}}\simeq400\ \mathrm{W\,m^{-1}\,K^{-1}}$. Le rapport $9000/400=22{,}5$ montre que le plasma coronal conduit environ 20 fois mieux la chaleur.

### Q41
> [!INDICATION]
> Nommer la loi fondamentale de la conduction thermique.

#### Solution
**Loi de Fourier** :

$$\boxed{\vec j_t = -\lambda(T)\overrightarrow{\nabla}T}$$

### Q42
> [!INDICATION]
> En régime permanent sans source, comparer les puissances thermiques qui traversent deux sphères concentriques. Chercher ensuite une primitive de $(T/T_0)^{5/2}$ par rapport à $T$.

#### Solution
En régime permanent sans source, la puissance thermique $4\pi r^2 j_r$ traversant une sphère centrée sur le Soleil est indépendante de son rayon. La loi de Fourier donne $j_r=-\lambda(T)\,dT/dr$, donc, pour une constante $C$,

$$r^2\lambda(T)\frac{dT}{dr}=-C.$$

Avec $u=(T/T_0)^{7/2}$, on a $\lambda(T)\,dT/dr=(2\lambda_0T_0/7)\,du/dr$. Par conséquent, $r^2\,du/dr$ est constant.

Ainsi, après intégration, $u$ est affine en $1/r$. Comme $u(r_0)=1$, son expression s'écrit $u=1-K(1/r_0-1/r)$. Il vient

$$\boxed{T(r) = T_0\left[1 - K\left(\frac{1}{r_0} - \frac{1}{r}\right)\right]^{2/7}}$$

### Q43
> [!INDICATION]
> Faire tendre $r \to \infty$ : $T \ll T_0$ impose une condition sur $K$ ; en déduire la loi $T(r)$.

#### Solution
On néglige $T(\infty)$ devant $T_0$. La limite du crochet de Q42 est alors nulle, d'où $1-K/r_0=0$. Dans cette approximation,

$$\boxed{K=r_0}$$

$$\boxed{T(r)=T_0\left(\frac{r_0}{r}\right)^{2/7}}$$

### IV.B — La mission Parker Solar Probe

### Q44
> [!INDICATION]
> Appliquer la loi de Q43 à $r_p=9{,}6R_s$. Le texte introductif de la partie I explique pourquoi un thermomètre classique convient mal à ce plasma. Qu'en déduire pour le bouclier ?

#### Solution
$$\boxed{T(r_p) = 10^6\left(\frac{1{,}2}{9{,}6}\right)^{2/7} \approx 5{,}5 \times 10^5\ \text{K}}$$

La température du plasma est très supérieure à $1400\ \mathrm K$. Si le bouclier était en équilibre thermique avec lui, il dépasserait donc sa limite de résistance. Or, d'après Q39, $n_e(r_p)\sim10^{11}\ \mathrm{m}^{-3}$. Dans ce milieu très ténu, la quantité d'énergie transmise par les particules dépend aussi de leur faible densité.

Le modèle de Q43 donne la densité de flux thermique radial **dans la couronne**,

$$j_r(r_p)=\frac{2\lambda(T(r_p))T(r_p)}{7r_p}\simeq 4{,}8\times 10^{-2}\ \mathrm{W\,m^{-2}}.$$

Ce flux ne mesure pas la puissance reçue par le bouclier. Sa température dépend notamment du rayonnement solaire absorbé et de la chaleur qu'il évacue. **Le bouclier peut donc suffire, mais les données ne permettent pas de garantir que sa température reste inférieure à $1400\ \mathrm K$.**

> [!PIEGE]
> Comparer deux températures ne suffit pas pour évaluer un transfert thermique. Il faut examiner les échanges d'énergie entre le bouclier et son environnement.

### Q45
> [!INDICATION]
> Demi-grand axe $a = (r_p + r_a)/2$ en u.a. ; troisième loi de Kepler avec $M_s$ ; convertir en jours.

#### Solution
Le demi-grand axe vaut $a=(r_p+r_a)/2=0{,}388$ u.a., soit $5{,}82\times10^{10}\ \mathrm m$. D'après la troisième loi de Kepler,

$$\boxed{T = 2\pi\sqrt{\frac{a^3}{\mathcal{G}M_s}} \approx 7{,}7 \times 10^6\ \text{s} \approx 89\ \text{jours}}$$

### Q46
> [!INDICATION]
> Évaluer l'énergie mécanique de la sonde au périhélie et utiliser son expression en fonction du demi-grand axe.

#### Solution
L'énergie mécanique par unité de masse sur une ellipse de demi-grand axe $a$ vaut $-\mathcal G M_s/(2a)$. En l'évaluant au périhélie, on obtient

$$\frac{v_p^2}{2}-\frac{\mathcal G M_s}{r_p}=-\frac{\mathcal G M_s}{2a}.$$

Avec $r_p=0{,}046\ \text{u.a.}=6{,}90\times10^9\ \mathrm m$, il vient

$$\boxed{v_p = \sqrt{\mathcal{G}M_s\left(\frac{2}{r_p} - \frac{1}{a}\right)} \approx 1{,}9 \times 10^5\ \text{m/s} \approx 190\ \text{km/s}}$$

### Q47
> [!INDICATION]
> Évaluer $r(\theta) = p/(1+e\cos\theta)$ en $\theta = 0$ (périhélie) et $\theta = \pi$ (aphélie) ; résoudre le système de deux équations pour $e$ et $p$.

#### Solution
Au périhélie, $p=r_p(1+e)$ et, à l'aphélie, $p=r_a(1-e)$. On égalise ces expressions pour obtenir $e$, puis on reporte dans la première.

$$\boxed{e = \frac{r_a - r_p}{r_a + r_p} \approx 0{,}88}$$

$$\boxed{p = \frac{2r_ar_p}{r_a + r_p} \approx 0{,}087\ \text{u.a.} \approx 1{,}3 \times 10^{10}\ \text{m}}$$

### Q48
> [!INDICATION]
> Utiliser l'équation polaire fournie pour trouver les deux angles au passage du seuil. Conserver les valeurs non arrondies des paramètres de l'ellipse.

> [!INDICATION]
> Exprimer $dt$ en fonction de $d\theta$ grâce à la loi des aires. Entre le périhélie et le seuil, par quelles valeurs peut-on encadrer $r^2$ ?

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

> [!METHODE]
> Pour évaluer l'intégrale à la calculatrice, partager $[0,\theta_{10}]$ en dix intervalles égaux. Remplacer $r^2$ sur chacun par sa valeur au milieu de l'intervalle, multiplier par la largeur $\theta_{10}/10$ et additionner. Recalculer $p$, $e$ et $v_p$ si le périhélie change.

#### Compléments de cours — Partie IV (conduction et orbites képlériennes)

**Conduction en régime permanent.** Sans terme source, la puissance thermique $4\pi r^2j_r$ est constante. La densité de flux $j_r=-\lambda(T)\,dT/dr$ décroît donc en $1/r^2$. Avec $\lambda=\lambda_0(T/T_0)^{5/2}$, la primitive fait intervenir $T^{7/2}$. La condition de Q43 donne $T\propto r^{-2/7}$.

**Mécanique képlérienne.** $T^2 = 4\pi^2a^3/(\mathcal{G}M)$. La conservation de l’énergie donne $v^2 = \mathcal{G}M(2/r - 1/a)$ ; éléments de l'ellipse $e = (r_a - r_p)/(r_a + r_p)$, $p = 2r_ar_p/(r_a+r_p) = a(1-e^2)$.

La loi des aires donne $dt=r^2\,d\theta/(r_p v_p)$. Encadrer $r^2$ entre ses valeurs extrêmes sur l'arc permet d'estimer la durée du passage.

## Partie V — Correction de trajectoire

Cette partie est de la chimie : thermochimie et propulsion (Q49–Q53), cinétique de la synthèse Raschig (Q54–Q59), dosage spectrophotométrique (Q60–Q65). **Rappels de cours** : loi de Hess ; premier principe en monobare ($\Delta H = Q_P$) et adiabatique ($Q = 0$) ; loi d'Arrhenius $k = Ae^{-E_a/(\mathcal{R}T)}$ ; loi de vitesse intégrée d'ordre 1, $t_{1/2} = \ln2/k'$ ; principe de Le Chatelier ; loi de Beer-Lambert $A = \varepsilon l c$ ; dilution $c_f = c_i V_i/V_f$.

### V.A — Propulseur à hydrazine

### Q49
> [!INDICATION]
> Compter les atomes de chaque élément. Sous quel état physique les produits se forment-ils et que se passe-t-il quand ils sont éjectés ?

#### Solution
$$\boxed{\mathrm{N_2H_4\,(l)} \to \mathrm{N_2\,(g)} + 2\mathrm{H_2\,(g)}}$$

Moteur à **monergol** : pas d'oxydant ni d'allumage, fiabilité ; les gaz chauds se détendent dans la tuyère et sont éjectés (poussée par conservation de la quantité de mouvement) ; produits légers ($M = 28$, 2 g/mol) → grande vitesse d'éjection.

### Q50
> [!INDICATION]
> Distinguer l'effet sur la vitesse de réaction et le devenir du catalyseur au cours d'un cycle.

#### Solution
Un **catalyseur** accélère la réaction en proposant un chemin d'énergie d'activation plus faible ; il est régénéré, donc absent du bilan.

### Q51
> [!INDICATION]
> Appliquer la loi de Hess. Quels sont les états standard de référence de l'azote et de l'hydrogène ?

#### Solution
Les enthalpies standard de formation de $\mathrm{N_2(g)}$ et de $\mathrm{H_2(g)}$ sont nulles, car ce sont les corps simples de référence. D'après la loi de Hess,

$$\boxed{\Delta_rH^\circ=-\Delta_fH^\circ(\mathrm{N_2H_4(l)})=-50{,}6\ \mathrm{kJ\,mol^{-1}}}$$

Cette enthalpie de réaction est négative. La réaction est donc **exothermique**.

### Q52
> [!INDICATION]
> Choisir un chemin fictif en deux étapes, l'une à température constante, l'autre à composition constante. Quelle grandeur se conserve dans les conditions de l'énoncé ?

#### Solution
L'évolution est adiabatique et la pression extérieure est constante. Si le seul travail est celui des forces de pression et si les états initial et final sont en équilibre mécanique avec l'extérieur, alors $\Delta H=Q=0$.

Pour une mole d'hydrazine liquide initialement à $298\ \mathrm K$, on décompose le bilan en deux étapes fictives. On fait d'abord réagir totalement l'hydrazine à $298\ \mathrm K$, puis on chauffe les gaz produits jusqu'à $T_f$. Avec des capacités thermiques molaires constantes, le bilan par mole d'hydrazine s'écrit

$$\Delta_r H^\circ + \left[C_{P,m}^\circ(\mathrm{N_2})+2C_{P,m}^\circ(\mathrm{H_2})\right]\Delta T=0.$$

Seuls les produits sont chauffés dans cette seconde étape.

$$\boxed{\Delta T = \frac{50{,}6 \times 10^3}{29{,}1 + 2 \times 28{,}8} = \frac{50{,}6 \times 10^3}{86{,}7} \approx 5{,}8 \times 10^2\ \text{K}}$$

($T_f \approx 880$ K si $T_i = 298$ K).

### Q53
> [!INDICATION]
> Examiner les hypothèses faites sur les produits, la chambre et les échanges avec l'extérieur.

#### Solution
On peut intégrer les capacités thermiques molaires des gaz entre $T_i$ et $T_f$ en tenant compte de leur variation avec la température. On peut aussi tenir compte de l'échauffement du catalyseur et des parois, des pertes thermiques et d'une éventuelle décomposition incomplète. Si le liquide entre à une température différente de la température de référence, il faut corriger son enthalpie initiale.

### V.B — Synthèse de l'hydrazine

### Q54
> [!INDICATION]
> Écrire le quotient de réaction en activités. À température fixée, quel terme varie lorsqu'on augmente l'activité de l'ammoniac ?

#### Solution
En assimilant l'activité de l'eau à l'unité, le quotient de la seconde réaction est

$$Q_r=\frac{a(\mathrm{N_2H_4})\,a(\mathrm{Cl^-})}{a(\mathrm{NH_2Cl})\,a(\mathrm{NH_3})\,a(\mathrm{HO^-})}.$$

À température fixée, augmenter l'activité de l'ammoniac, les autres activités restant inchangées, diminue $Q_r$ sans modifier $K^\circ$. À partir de l'équilibre, on obtient alors $Q_r<K^\circ$. L'évolution dans le sens direct est favorisée, ce qui augmente le rendement en hydrazine par rapport à la monochloramine introduite.

### Q55
> [!INDICATION]
> $\mathrm{NH_3}$ en large excès (1,00 mol/L $\gg$ 2,00 × 10⁻³ mol/L) : pseudo-ordre. Tester la loi intégrée de l'ordre 1, $\ln([A]_0/[A]) = k't$, sur le tableau 2.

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
> [!INDICATION]
> La pente mesurée est $k' = k[\mathrm{NH_3}]_0$ avec $[\mathrm{NH_3}]_0 = 1{,}00$ mol/L.

#### Solution
La pente de la droite ajustée en imposant le passage par l'origine vaut $k'\simeq 7{,}17\times10^{-3}\ \mathrm{min}^{-1}$. En divisant par $[\mathrm{NH_3}]_0=1{,}00\ \mathrm{mol\,L^{-1}}$, on trouve

$$\boxed{k \approx 7{,}2 \times 10^{-3}\ \text{L}\cdot\text{mol}^{-1}\cdot\text{min}^{-1}}$$

### Q57
> [!INDICATION]
> Chercher les variables qui permettent de transformer la loi d'Arrhenius en une relation affine.

#### Solution
On mesure $k$ à plusieurs températures connues en thermostatant le milieu et en maintenant les autres conditions identiques, notamment le pH. La loi d'Arrhenius donne $\ln k = \ln A - \dfrac{E_a}{\mathcal{R}}\dfrac{1}{T}$. La pente de la droite $\ln k = f(1/T)$ donne $E_a = -\mathcal{R}\times\text{pente}$.

### Q58
> [!INDICATION]
> Utiliser le rapport des constantes de vitesse aux deux températures. Peut-on encore traiter la concentration d'ammoniac comme constante ?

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

En utilisant la pente ajustée de Q56 avant arrondi, $k(T_2)\simeq13{,}5\ \mathrm{L\,mol^{-1}\,min^{-1}}$. L'ammoniac est encore en large excès (30 moles pour une mole de monochloramine). Dans le modèle de pseudo-ordre 1, $k'=k(T_2)[\mathrm{NH_3}]_0\simeq404\ \mathrm{min^{-1}}$, soit, si la loi simplifiée reste applicable,

$$\boxed{t_{1/2} = \frac{\ln2}{k'} \approx 1{,}7 \times 10^{-3}\ \text{min} \approx 0{,}10\ \text{s}}$$

### Q59
> [!INDICATION]
> Utiliser le produit ionique de l'eau pour faire apparaître l'activité des ions hydroxyde. Décomposer ensuite la vitesse en deux termes.

#### Solution
À température fixée, $K_e=a(\mathrm{H_3O^+})a(\mathrm{HO^-})$ et $a(\mathrm{H_3O^+})=10^{-\mathrm{pH}}$. Ainsi $10^{\mathrm{pH}}=a(\mathrm{HO^-})/K_e$. Dans l'approximation des solutions diluées, $a(\mathrm{HO^-})\simeq[\mathrm{HO^-}]/c^\circ$ avec $c^\circ=1\ \mathrm{mol\,L^{-1}}$.

En posant $k_{\mathrm{HO^-}}=k_2/(K_e c^\circ)$, on obtient

$$\boxed{k\simeq k_1+k_{\mathrm{HO^-}}[\mathrm{HO^-}]}$$

La vitesse est donc la somme de deux contributions,

$$v\simeq k_1[\mathrm{NH_2Cl}][\mathrm{NH_3}]+k_{\mathrm{HO^-}}[\mathrm{HO^-}][\mathrm{NH_2Cl}][\mathrm{NH_3}].$$

Cette somme est compatible avec **deux voies parallèles**, l'une indépendante du pH et l'autre accélérée par les ions hydroxyde. Dans une interprétation par catalyse basique, l'ion qui intervient comme catalyseur est régénéré. Il faut distinguer ce rôle cinétique de la consommation stœchiométrique de $\mathrm{HO^-}$ dans le bilan global.

### V.C — Analyse de la pureté de l'hydrazine

### Q60
> [!INDICATION]
> Sur la figure 8, relier le spectre d'absorption de gauche à la pente de la droite d'étalonnage de droite.

#### Solution
D'après le spectre de la figure 8, le coefficient d'absorption molaire de l'azine est maximal à **$455\ \mathrm{nm}$**. À épaisseur de cuve fixée, la pente $\partial A/\partial c=\varepsilon(\lambda)l$ est donc maximale. C'est là que la mesure est **la plus sensible aux variations de concentration**. De plus, au sommet de la bande, une petite erreur de réglage de la longueur d'onde influe peu sur l'absorbance.

### Q61
> [!INDICATION]
> Nommer la loi illustrée par la droite de la figure 8 droite ; donner le nom et l'unité de chaque terme.

#### Solution
**Loi de Beer-Lambert** :

$$\boxed{A = \varepsilon(\lambda)\,l\,c}$$

$A$ est l'absorbance, sans unité ; $\varepsilon = 58\,050$ L·mol⁻¹·cm⁻¹ (coefficient d'absorption molaire) ; $l = 1$ cm (épaisseur de cuve) ; $c$ en mol/L (concentration en azine).

La pente de la droite vaut $0{,}05805\ \mathrm{L\,\mu mol^{-1}}$, soit $58\,050\ \mathrm{L\,mol^{-1}}$. Elle est égale à $\varepsilon l$, ce qui donne bien $l=1\ \mathrm{cm}$.

### Q62
> [!INDICATION]
> Dilution au 1/100 avec verrerie jaugée : quelles fiole et pipette choisir pour un facteur 100 en une opération ?

#### Solution
Prélever $1{,}00$ mL de solution mère avec une **pipette jaugée de 1 mL**, introduire dans une **fiole jaugée de 100 mL**, compléter au trait de jauge avec de l'eau distillée, homogénéiser. Facteur de dilution $100/1 = 100$.

### Q63
> [!INDICATION]
> La coloration doit être complète et stable avant la mesure : pourquoi attendre 20 minutes ?

#### Solution
La formation de l'azine prend du temps. Le délai de 20 minutes permet d'attendre la stabilisation de l'absorbance. Le dosage suppose que la réaction avec le PDAB en excès est alors quantitative. Une mesure prématurée conduirait à une absorbance trop faible et à une **sous-estimation** de la teneur.

### Q64
> [!INDICATION]
> Beer-Lambert dans $S_1$ : $c_{azine} = A_1/(\varepsilon l)$ ; stœchiométrie 1 $\mathrm{N_2H_4}$ → 1 azine ; tenir compte de la dilution 5,0 mL → 50 mL entre $S_0$ et $S_1$.

#### Solution
La droite d'étalonnage de la figure 8 donne

$$c_{\mathrm{azine}}(S_1)=\frac{0{,}90}{0{,}05805}\ \mathrm{\mu mol\,L^{-1}}\simeq 1{,}55\times10^{-5}\ \mathrm{mol\,L^{-1}}.$$

D'après la figure 7, une mole d'hydrazine consommée donne une mole d'azine. La quantité d'azine formée dans les $50\ \mathrm{mL}$ de $S_1$ est donc égale à la quantité d'hydrazine introduite avec les $5{,}0\ \mathrm{mL}$ de $S_0$. On a ainsi

$$c(\mathrm{N_2H_4},S_0)\times 5{,}0\ \mathrm{mL}=c_{\mathrm{azine}}(S_1)\times 50\ \mathrm{mL}.$$

$$\boxed{c(\mathrm{N_2H_4}, S_0) \approx 1{,}55 \times 10^{-4}\ \text{mol}\cdot\text{L}^{-1}}$$

### Q65
> [!INDICATION]
> Reconstituer les deux dilutions qui ont conduit à $S_0$. Comparer ensuite la masse d'hydrazine dans un litre d'échantillon à la masse de ce litre.

#### Solution
Le passage de $V$ à $2V$ divise la concentration par deux, puis la dilution suivante la divise par $10^5$. Ainsi,

$$c_{\text{éch}}=2\times10^5\,c(\mathrm{N_2H_4},S_0)\simeq31{,}0\ \mathrm{mol\,L^{-1}}.$$

On assimile la masse volumique de l'échantillon à celle de l'hydrazine liquide, soit $\rho=1005\ \mathrm{g\,L^{-1}}$. La teneur massique vaut $w=c_{\text{éch}}M/\rho$, d'où

$$\boxed{w = \frac{31{,}0 \times 32{,}0}{1005} \approx 0{,}987 \approx 98{,}7\ \%}$$

**Conclusion.** La teneur estimée de $98{,}7\,\%$ est inférieure aux $99{,}5\,\%$ exigés. D'après cette mesure, l'échantillon n'atteint pas la pureté du grade spatial.

> [!PIEGE]
> Ne pas oublier le facteur 2 de la première dilution (volume $V$ porté à $2V$) dans la remontée à l'échantillon, et convertir la masse volumique en g/L.

#### Compléments de cours — Partie V (thermochimie, cinétique, spectrophotométrie)

**Thermochimie de la décomposition.** Loi de Hess : $\Delta_rH^\circ = \sum\nu_i\Delta_fH_i^\circ$. Sous les hypothèses de Q52, le premier principe donne $\Delta H = Q_P$ ; si de plus la transformation est adiabatique, $\Delta H = 0$ : l'enthalpie de réaction est compensée par l'échauffement des produits, $\Delta T = \dfrac{-\Delta_rH^\circ}{\sum_{\text{produits}}\nu_i C_{P,m,i}}$. Un monergol (ici $\mathrm{N_2H_4}$) se décompose sur catalyseur en gaz chauds qui produisent la poussée par détente dans la tuyère.

**Cinétique formelle.** Loi de vitesse $v = k[A]^\alpha[B]^\beta$ ; en large excès de B, pseudo-ordre : $v \approx k'[A]^\alpha$. Ordre 1 intégré : $\ln([A]_0/[A]) = k't$, $t_{1/2} = \ln2/k'$.

D'après la loi d'Arrhenius, $k = Ae^{-E_a/(\mathcal{R}T)}$, donc $\ln k$ est affine en $1/T$ avec une pente $-E_a/\mathcal{R}$.

Une constante de vitesse de la forme $k=k_1+k_2 10^{\mathrm{pH}}$ est compatible avec deux voies parallèles, dont une catalysée par $\mathrm{HO^-}$ puisque $10^{\mathrm{pH}}\propto[\mathrm{HO^-}]$ à température fixée en solution diluée.

**Spectrophotométrie et dilutions.** En solution diluée, la loi de Beer-Lambert s'écrit $A=\varepsilon(\lambda)lc$ à longueur d'onde fixée. Le choix de $\lambda_{\max}$ maximise la sensibilité. Dilution : $c_f = c_i V_i/V_f$ (verrerie jaugée : pipette jaugée + fiole jaugée). Titrage : réaction totale (réactif en excès, attente de la fin de réaction), puis mesure de $A$, puis remontée par les facteurs de dilution jusqu'à l'échantillon, et teneur massique $w = cM/\rho$.

## Bilan

**Méthodes à retenir** :

- **Thermométrie stellaire** : Boltzmann ($n = n_0e^{-E_p/(k_BT)}$, $H = k_BT/(mg)$) ; en champ sphérique $\ln n$ affine en $1/r$.
  Équipartition $\frac{3}{2}k_BT$ par particule, d'où le critère approché de Q9 ($3k_BT > E_i$) ; élargissement Doppler $\Delta\lambda = \lambda_0\sqrt{k_BT/(mc^2)}$ (Q1–Q19).
- **Électromagnétisme et diffusion** : OPPH, $\vec\Pi = \varepsilon_0cE^2\vec u_z$, $I = \varepsilon_0cE_0^2/2$ ; section efficace de Thomson $\sigma = (8\pi/3)r_e^2 = 6{,}65 \times 10^{-29}$ m² ; colonne de plasma $I(h) = I(0)e^{-N\sigma}$, $f \approx N\sigma$ en régime mince (Q20–Q28).
- **Plasma et radio** : $\sigma(\omega) = n_ee^2/(im_e\omega)$, $k^2 = (\omega^2-\omega_p^2)/c^2$, propagation ssi $\omega > \omega_p$ ; oscillations plasma à $\omega_p$ par linéarisation.
  $f_p \approx 90$ MHz à $10^{14}$ m⁻³, au-dessus de la fréquence de coupure de l'ionosphère ; sursaut de type III : $v = -(2r^2/(fbR_s))\,df/dt \approx c/3$ (Q29–Q39).
- **Conduction et orbites** — En régime permanent, $r^2\lambda(T)dT/dr$ est constant. Avec $\lambda\propto T^{5/2}$ et la condition de Q43, on obtient $T\propto r^{-2/7}$. La température du plasma ne suffit pas à déterminer celle du bouclier.
  Avec les données de Q45, la période vaut environ 89 jours, $v_p\simeq190\ \mathrm{km/s}$ et $e\simeq0{,}88$. La durée à $r\leq10R_s$ vaut environ 3,9 h par la loi des aires. Elle passe à 8,2 h si l'on retient le périhélie de Q44 (Q40–Q48).
- **Chimie de l'hydrazine** : $\mathrm{N_2H_4 \to N_2 + 2H_2}$, $\Delta_rH^\circ = -50{,}6$ kJ/mol, $\Delta T_{adiabatique} \approx 5{,}8 \times 10^2$ K.
  Cinétique Raschig d'ordre 1 en $\mathrm{NH_2Cl}$, $k \approx 7{,}2 \times 10^{-3}$ L·mol⁻¹·min⁻¹ à 27,3 °C, $E_a = 74$ kJ/mol, $t_{1/2} \approx 0{,}1$ s à 130 °C.
  La loi $k = k_1 + k_2 10^{\mathrm{pH}}$ est compatible avec deux voies dont une catalysée par $\mathrm{HO^-}$ ; dosage Beer-Lambert à 455 nm → teneur ≈ 98,7 % < 99,5 % (Q49–Q65).

**Pré-requis à revoir** : statistique de Boltzmann et atmosphères, équipartition et effet Doppler, équations de Maxwell dans le vide et dans un conducteur, loi de Fourier et changement de variable $T^{7/2}$, mécanique képlérienne (énergie mécanique, loi des aires), loi de Hess et premier principe en monobare, cinétique formelle (ordres, Arrhenius), Beer-Lambert et dilutions.

**Questions classiques transposables** : Q1–Q3 (hauteur d'échelle atmosphérique), Q17–Q18 (largeur Doppler = thermomètre), Q25 (section efficace de Thomson), Q26–Q28 (épaisseur optique d'une colonne), Q30–Q31 (propagation dans un plasma, fréquence de coupure), Q36 (pulsation plasma), Q42–Q44 (profil de température conductif), Q45–Q48 (Kepler et durée de passage), Q52 (ΔT adiabatique monobare), Q55–Q58 (ordre 1, Arrhenius, t₁/₂), Q64–Q65 (dosage avec dilutions en cascade).
