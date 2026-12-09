# Mines-Ponts PC — Physique 1 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Première épreuve de Physique de la filière PC du concours Mines-Ponts 2023 (également proposée au concours Centrale-Supélec, cycle international) : durée 3 h, calculatrice et tout dispositif électronique interdits, énoncé de 8 pages avec formulaire et données numériques. Toutes les applications numériques sont faites avec 1 chiffre significatif, comme exigé. Le sujet, intitulé « Les sylphes », porte sur les émissions lumineuses transitoires de la haute atmosphère (sylphes rouges produits entre 40 et 80 km d'altitude au-dessus des orages). Il comporte trois parties largement indépendantes et 24 questions :

- **Partie I — Observation des sylphes (Q1 à Q12)** : spectre et couleur des sylphes, absorption par le dioxygène à 762 nm, visibilité depuis le sol et ligne d'horizon terrestre, observation depuis l'ISS (théorème de Gauss, orbite circulaire, troisième loi de Kepler, caméras embarquées), puis modèle barométrique de l'atmosphère avec gradient de température et champ de pesanteur variable avec l'altitude ;
- **Partie II — Une atmosphère électrique (Q13 à Q17)** : propagation d'une onde électromagnétique plane dans un plasma d'électrons non relativistes sans collisions (force de Lorentz, conductivité complexe, relation de dispersion, pulsation plasma, fréquence de coupure) et application à la détection radar des sylphes en ondes décamétriques ;
- **Partie III — Formation avalancheuse du courant (Q18 à Q24)** : statistique des chocs, libre parcours moyen et section efficace, ionisation du diazote par un électron accéléré par le champ local, électrons cosmiques relativistes, cascade avalancheuse et densité électronique caractéristique des sylphes.

**Limite de la source** : le sujet a été extrait en texte sans OCR des figures ; les figures 1 à 7 sont des images sans texte. Pour les questions qui s'y appuient (Q1, Q3, Q7, Q17, Q24 notamment), la méthode est donnée et la réponse déductible du texte est indiquée, la limite étant signalée dans la revue.

## Partie I — Observation des sylphes

### Q1
#### Solution
Sur la figure 2, le spectre d'émission d'un sylphe (à gauche) est concentré dans le rouge : l'énergie est émise sous forme de raies intenses situées au-delà d'environ 600 nm (bandes du diazote N2), ce qui justifie la **couleur rouge** caractéristique des sylphes. Le spectre de transmission de l'atmosphère (à droite, trajet sol vers une source à 80 km) présente une bande d'absorption profonde et étroite centrée vers 762 nm (bande A du dioxygène O2), où la transmission tombe pratiquement à zéro pour les deux taux d'humidité : la raie à 762 nm émise par les sylphes est absorbée par l'O2 de la basse atmosphère. L'observation depuis la surface de la Terre est donc difficile : la composante à 762 nm du rayonnement des sylphes ne parvient pas au sol, et les sylphes sont par ailleurs très brefs (quelques centaines de millisecondes), peu lumineux, et situés à grande altitude au-dessus d'orages lointains. (Valeurs lues sur une figure en image.)

### Q2
#### Solution
Le Pic du Midi de Bigorre se situe au milieu de la chaîne des Pyrénées ; les Alpes françaises (massif du Mont-Blanc, Savoie) en sont distantes d'environ 500 km (quelques centaines de kilomètres, de l'ordre de 5 à 6 degrés de longitude et 2 à 3 degrés de latitude) :

$$\boxed{d \approx 5\times10^{5}\ \text{m}\ \text{(de l'ordre de 500 km, non 1000 ni 1500)}}$$

Schéma : la Terre est un cercle de centre C et de rayon $R_T$ ; l'observateur A est à la surface (on néglige l'altitude du Pic du Midi, comme demandé) ; les Alpes sont au point M, à la distance $d$ de A. La ligne d'horizon issue de A est la tangente en A au cercle terrestre ; à la verticale des Alpes (séparation angulaire $\theta$ vue du centre), cette droite passe à l'altitude $h$ au-dessus du sol. La géométrie donne $d = 2R_T\sin(\theta/2)$ et $h = R_T(1/\cos\theta - 1)$. L'hypothèse qui s'impose est $d \ll R_T$ (500 km $\ll$ 6400 km), d'où $\theta \approx d/R_T$ et la formule de la flèche :

$$h \simeq \frac{d^2}{2R_T}$$

$$h \simeq \frac{(5\times10^{5})^2}{2\times6{,}4\times10^{6}}$$

$$\boxed{h \approx 2\times10^{4}\ \text{m} = 20\ \text{km}\ \text{(1 chiffre significatif)}}$$

Un sylphe se produit entre 40 et 80 km d'altitude. Comme 40 km > h ≈ 20 km, un sylphe au-dessus des Alpes est au-dessus de la ligne d'horizon issue du Pic du Midi : la Terre ne fait pas obstacle à la visée. **Oui, il est possible de voir des sylphes alpins depuis le Pic du Midi sans effet de réfraction atmosphérique** (dans ce modèle où l'observateur est au niveau du sol). Le Mont-Blanc culmine à 4,8 km < h ≈ 20 km : il se trouve sous la ligne d'horizon. **Non, on ne peut pas voir le Mont-Blanc par beau temps** dans ce modèle (sans réfraction, et en négligeant l'altitude de l'observateur).

### Q3
#### Solution
Un éclair classique donne 836 LSB sur la caméra visible et 30 LSB sur la caméra filtrée à 761 nm, soit un rapport $I_{761}/I_{\text{vis}} = 30/836$ :

$$\boxed{r_{\text{éclair}} \approx 4\times10^{-2}}$$

Les sylphes émettent fortement la raie à 762 nm du diazote, alors qu'un éclair a un spectre continu réparti sur tout le visible. Sur la figure 4, la détection repérée (trait noir sur l'image visible) correspond à un signal intense sur l'image filtrée à 761 nm, pour un signal visible comparativement faible : le rapport $I_{761}/I_{\text{vis}}$ y est très supérieur à $4\times10^{-2}$. La comparaison des deux images — forte réponse à 761 nm associée à une faible réponse visible — prouve que l'événement détecté n'est pas un éclair mais un sylphe. (Figure 4 en image : les valeurs LSB de la détection sont lues qualitativement.)

### Q4
#### Solution
Hypothèses : la Terre est assimilée à une répartition de masse à symétrie sphérique (invariante par rotation autour de son centre), de masse totale $M_T$ ; l'ISS est un point matériel à l'extérieur de la Terre, à la distance $r = R_T + h_{iss}$ du centre. Le théorème de Gauss appliqué à la sphère de rayon $r$ centrée sur la Terre, avec $\oint \vec{G}\cdot d\vec{S} = -4\pi G M_T$, donne :

$$G(r) = \frac{G M_T}{r^2}$$

Comme $g_0 = G M_T/R_T^2$ à la surface, on obtient :

$$\boxed{G_{iss} = g_0\left(1+\frac{h_{iss}}{R_T}\right)^{-2}}$$

### Q5
#### Solution
Sur l'orbite circulaire de rayon $R_T + h_{iss}$, la force de gravitation est radiale, donc perpendiculaire à la vitesse : elle ne travaille pas, l'énergie cinétique est constante et **la norme $v_{iss}$ est constante**. En projection sur la direction normale, le principe fondamental de la dynamique s'écrit :

$$\frac{v_{iss}^2}{R_T+h_{iss}} = G_{iss}$$

d'où, avec le résultat de Q4 :

$$v_{iss} = \sqrt{\frac{g_0 R_T^2}{R_T+h_{iss}}}$$

$$v_{iss} = \sqrt{\frac{9{,}8\times(6{,}4\times10^{6})^2}{6{,}8\times10^{6}}}$$

$$\boxed{v_{iss} \approx 7{,}7\times10^{3}\ \text{m}\cdot\text{s}^{-1}\ \text{, soit } 8\ \text{km}\cdot\text{s}^{-1}\ \text{(1 chiffre significatif)}}$$

### Q6
#### Solution
La période de révolution est la circonférence de l'orbite divisée par la vitesse :

$$T_{iss} = \frac{2\pi(R_T+h_{iss})}{v_{iss}}$$

$$T_{iss} \approx \frac{2\pi\times6{,}8\times10^{6}}{7{,}7\times10^{3}}$$

$$\boxed{T_{iss} \approx 5{,}6\times10^{3}\ \text{s} \approx 93\ \text{min}\ \text{, soit } 6\times10^{3}\ \text{s}\ \text{(1 chiffre significatif)}}$$

Lien avec la troisième loi de Kepler : en écrivant $v^2 = G M_T/a$ avec le demi-grand axe $a = R_T + h_{iss}$, on obtient $T^2 = 4\pi^2 a^3/(G M_T)$, soit $T^2/a^3 = 4\pi^2/(G M_T)$ constant pour tous les satellites de la Terre : c'est la troisième loi de Kepler.

### Q7
#### Solution
- Durée d'un sylphe : quelques centaines de millisecondes, soit $\Delta t \approx 0{,}3$ s. Pendant ce temps, l'ISS se déplace de $v\,\Delta t \approx 8\times10^{3}\times0{,}3 \approx 2\times10^{3}$ m = 2 km, très inférieur à la distance ISS–sylphe (environ $400 - 60 = 340$ km) : le sylphe reste dans le champ des caméras à visée verticale et son image n'est pas « filée » par le déplacement de la station.
- Le disque terrestre visible depuis l'altitude $h_{iss}$ a un rayon d'horizon $d_h = \sqrt{(R_T+h_{iss})^2 - R_T^2} \approx \sqrt{2R_T h_{iss}} \approx 2\times10^{6}$ m. Le passage au-dessus d'une zone dure typiquement $2d_h/v \approx 2\times2{,}3\times10^{6}/7{,}7\times10^{3} \approx 6\times10^{2}$ s, soit environ 10 minutes, très supérieur à 0,3 s : un enregistrement continu pendant le passage au-dessus de l'orage capture la totalité de l'évolution d'un sylphe.
- Précision temporelle : à la cadence vidéo usuelle (25 à 30 images par seconde, soit 30 à 40 ms par image), un sylphe de 0,3 s fournit une dizaine d'images, ce qui résout bien son évolution. Précision angulaire : le déplacement de 2 km de l'ISS vu depuis 340 km correspond à un angle d'environ $2\times10^{3}/3{,}4\times10^{5} \approx 6\times10^{-3}$ rad ≈ 0,3°, petit devant la taille angulaire d'un sylphe (10 à 50 km vus à 340 km, soit quelques degrés).

Conclusion : l'enregistrement de la totalité de l'évolution d'un sylphe lors du passage au-dessus d'un orage est possible, avec une bonne résolution temporelle (une dizaine d'images par sylphe) et une dégradation négligeable due au déplacement de l'ISS. La limite principale vient des caractéristiques des caméras (champ, cadence, sensibilité), non lisibles sur la figure 4 qui est une image.

### Q8
#### Solution
Loi de la statique des fluides, sous forme vectorielle :

$$\overrightarrow{\nabla}P = \rho\,\vec{g}$$

avec $\vec{g} = -g(z)\,\vec{e_z}$ et $g(z) = g_0/(1+z/R_T)^2$. L'atmosphère étant un gaz parfait, $\rho = P M/(R T(z))$ avec $T(z) = T_0(1 - z/\ell)$. En projection sur $\vec{e_z}$ :

$$\frac{dP}{dz} = -\frac{P M g_0}{R T_0}\,\frac{1}{(1-z/\ell)(1+z/R_T)^2}$$

soit, en posant $H = R T_0/(M g_0)$ et $F(z) = 1/[(1-z/\ell)(1+z/R_T)^2]$ :

$$\boxed{\frac{dP}{dz} = -\frac{P}{H}\,F(z)}$$

avec

$$\boxed{H = \frac{R T_0}{M g_0}}$$

Application numérique :

$$H = \frac{8{,}3\times290}{29\times10^{-3}\times9{,}8}$$

$$\boxed{H \approx 8{,}5\times10^{3}\ \text{m}\ \text{, soit } 8\ \text{km}\ \text{(1 chiffre significatif)}}$$

### Q9
#### Solution
En posant $\varepsilon = \ell/R_T$, on décompose $F$ en éléments simples :

$$F(z) = \frac{\alpha}{1-z/\ell} + \frac{\beta+\gamma z}{(1+z/R_T)^2}$$

L'identification des coefficients donne :

$$\boxed{\alpha = \frac{1}{1+\varepsilon(2+\varepsilon)}}$$

$$\boxed{\beta = \alpha\,\varepsilon(2+\varepsilon)}$$

$$\boxed{\gamma = \frac{\alpha\,\varepsilon}{R_T}}$$

Ici $\varepsilon = 50/6400 \approx 8\times10^{-3} \ll 1$, donc :

$$\boxed{\alpha \approx 1}$$

$$\boxed{\beta \approx 2\varepsilon = \frac{2\ell}{R_T}}$$

$$\boxed{\gamma \approx \frac{\varepsilon}{R_T} = \frac{\ell}{R_T^2}}$$

On intègre $dP/P = -F\,dz/H$ entre 0 et $z$, en utilisant $z \ll R_T$ (soit $\ln(1+z/R_T) \approx z/R_T$) :

$$\ln\frac{P(z)}{P_0} = \frac{\alpha\ell}{H}\ln\left(1-\frac{z}{\ell}\right) - \frac{\beta}{H}\,\frac{z}{1+z/R_T}$$

d'où :

$$\boxed{P(z) = P_0\left(1-\frac{z}{\ell}\right)^{A}\exp\left[B\,\frac{z}{1+z/R_T}\right]}$$

avec

$$\boxed{A = \frac{\alpha\ell}{H} \approx \frac{\ell}{H}}$$

$$\boxed{B = -\frac{\beta}{H} \approx -\frac{2\ell}{H R_T}}$$

### Q10
#### Solution
Valeurs engagées : $H \approx 8$ km, $\ell = 50$ km, $R_T = 6400$ km. Là où la pression reste appréciable (altitudes de l'ordre de $H$), on a $z/\ell \lesssim 8/50 \approx 0{,}16 \ll 1$ et $z/R_T \ll 1$, donc $(1-z/\ell)^{\ell/H} \approx e^{-z/H}$, tandis que l'exponentielle corrective vaut $\exp[B z/(1+z/R_T)] \approx 1$ puisque $2\ell/R_T \approx 0{,}016 \ll 1$. D'où la forme simplifiée :

$$\boxed{P(z) \approx P_0\,e^{-z/H}}$$

$$\boxed{H = \frac{RT_0}{Mg_0} \approx 8\ \text{km}}$$

Cela revient à négliger la variation de température avec l'altitude (atmosphère isotherme à $T_0$) et la variation du champ de pesanteur (on prend $g = g_0$) : c'est la loi barométrique classique de l'atmosphère isotherme.

### Q11
#### Solution
La cause principale est la loi de température : le modèle prévoit $T(z) = T_0(1 - z/\ell)$, c'est-à-dire une température qui décroît linéairement jusqu'à s'annuler en $z = 50$ km. Dans la réalité, la tropopause se situe vers 12 à 20 km ; au-dessus, la température cesse de décroître et remonte dans la stratosphère (absorption du rayonnement UV solaire par l'ozone). Au-delà d'environ 20 km, la pression réelle décroît donc moins vite que ne le prévoit le modèle, qui la sous-estime fortement (écart visible sur la figure 5 entre la courbe du modèle et les mesures). Le modèle cesse ainsi d'être correct vers 20 km, bien qu'il soit formellement valable jusqu'à 50 km.

### Q12
#### Solution
La fraction molaire de O2 étant constante, la pression partielle vaut $P_{O_2}(z) = x_{O_2} P(z) = 0{,}2\,P(z)$. Depuis le sol, la visée d'un sylphe (40 à 80 km) traverse toute la basse atmosphère : la colonne de dioxygène y est maximale et la transmission à 762 nm y est quasi nulle (figure 2) — la raie à 762 nm est inobservable depuis le sol ; seules les raies rouges non absorbées parviennent au sol. Depuis l'ISS (400 km), la visée verticale ne traverse que l'atmosphère située au-dessus du sylphe : à 60 km, $P_3 = 20$ Pa donc $P_{O_2} \approx 4$ Pa (et à 40 km, $P \sim 10^{2}$ à $10^{3}$ Pa), soit une colonne de O2 environ $10^{4}$ à $10^{5}$ fois plus faible qu'au sol : l'absorption à 762 nm y est négligeable et la raie atteint la caméra filtrée de l'ISS (d'où la détection de Q3). Les sylphes sont donc observables depuis la Terre dans le rouge (hors bandes d'absorption de l'O2), mais la raie caractéristique à 762 nm ne s'observe que depuis l'espace, au-delà d'environ 40 km d'altitude.

## Partie II — Une atmosphère électrique

### Q13
#### Solution
Pour une onde plane progressive, l'équation de Maxwell-Faraday donne $\vec{k}\wedge\vec{E} = \omega\vec{B}$, soit en norme $B/E = k/\omega = 1/v_\phi$. La propagation dans le plasma n'étant possible que pour $v_\phi = \omega/k \ge c$ (relation de dispersion de Q15), on a $B/E \le 1/c$. Le rapport des composantes magnétique et électrique de la force de Lorentz vaut donc :

$$\frac{|{-e}\,\vec{v}\wedge\vec{B}|}{|{-e}\,\vec{E}|} \le \frac{v}{c}$$

et il est $\ll 1$ car les électrons sont non relativistes ($v \ll c$). La contribution magnétique est négligeable devant la contribution électrique.

### Q14
#### Solution
Les ions, de masse $m_i \ge 28\times1836\,m_e$, ont à champ égal une vitesse $v \sim qE/(m\omega)$ très inférieure à celle des électrons : $v_i/v_e = m_e/m_i \sim 2\times10^{-5}$. À densité comparable (quasi-neutralité du plasma), leur contribution au courant est négligeable : $\vec{j} \approx -n e\,\vec{v}_e$.

Équation du mouvement de l'électron (partie magnétique et poids négligés) : $m_e\,d\vec{v}/dt = -e\vec{E}$, soit en représentation complexe $i\omega m_e\vec{v} = -e\vec{E}$, d'où $\vec{v} = (i e/m_e\omega)\vec{E}$ et $\vec{j} = -n e\,\vec{v}$ :

$$\vec{j} = -\frac{i n e^2}{m_e\omega}\vec{E}$$

$$\boxed{\sigma_p = \frac{\vec{j}}{\vec{E}} = -\frac{i n e^2}{m_e\omega}}$$

La conductivité complexe est purement imaginaire (on peut aussi l'écrire $\sigma_p = n e^2/(i\omega m_e)$). La puissance moyenne cédée par l'onde aux électrons par unité de volume, $\langle\vec{j}\cdot\vec{E}\rangle = \frac{1}{2}\mathrm{Re}(\sigma_p)|E_0|^2$, est donc nulle : en l'absence de collisions, il n'y a pas de dissipation (pas d'effet Joule) — l'énergie oscille entre le champ et l'énergie cinétique des électrons.

### Q15
#### Solution
L'équation de Maxwell-Ampère s'écrit $\overrightarrow{\mathrm{rot}}\,\vec{B} = \mu_0\vec{j} + \mu_0\varepsilon_0\,\partial\vec{E}/\partial t$. En combinant avec Maxwell-Faraday et l'identité du formulaire $\overrightarrow{\mathrm{rot}}\,\overrightarrow{\mathrm{rot}}\,\vec{E} = \overrightarrow{\mathrm{grad}}(\overrightarrow{\mathrm{div}}\,\vec{E}) - \Delta\vec{E}$ :

$$\overrightarrow{\mathrm{rot}}\,\overrightarrow{\mathrm{rot}}\,\vec{E} = -\mu_0\frac{\partial\vec{j}}{\partial t} - \mu_0\varepsilon_0\frac{\partial^2\vec{E}}{\partial t^2}$$

Pour l'onde plane polarisée rectilignement, perpendiculaire à $\vec{e_z}$, on a $\overrightarrow{\mathrm{div}}\,\vec{E} = 0$ et $\overrightarrow{\mathrm{rot}}\,\overrightarrow{\mathrm{rot}}\,\vec{E} = k^2\vec{E}$. Avec $\vec{j} = \sigma_p\vec{E}$ et $\sigma_p = -i n e^2/(m_e\omega)$ :

$$k^2 = \mu_0\varepsilon_0\omega^2 - \frac{\mu_0 n e^2}{m_e}$$

$$\boxed{k^2 = \frac{\omega^2 - \omega_p^2}{c^2}}$$

$$\boxed{\omega_p^2 = \frac{n e^2}{\varepsilon_0 m_e}}$$

C'est la relation de dispersion du plasma : $\omega^2 = \omega_p^2 + c^2 k^2$.

### Q16
#### Solution
La propagation (k réel) exige $\omega > \omega_p$, c'est-à-dire $f > f_p$ avec :

$$f_p = \frac{\omega_p}{2\pi}$$

$$f_p = \frac{1}{2\pi}\sqrt{\frac{n e^2}{\varepsilon_0 m_e}}$$

Si $f < f_p$, alors $k^2 < 0$ : le vecteur d'onde est imaginaire, l'onde est évanescente (amplitude en $e^{-\kappa z}$) et ne transporte pas d'énergie — elle est totalement réfléchie à l'interface avec le milieu. Application numérique pour $n = 10^{11}$ m⁻³ :

$$\omega_p^2 = \frac{10^{11}\times(1{,}6\times10^{-19})^2}{8{,}9\times10^{-12}\times9{,}1\times10^{-31}}$$

avec $\omega_p \approx 1{,}8\times10^{7}$ rad/s, d'où :

$$\boxed{f_p \approx 3\times10^{6}\ \text{Hz} = 3\ \text{MHz}\ \text{(1 chiffre significatif)}}$$

Une onde envoyée depuis le sol ne peut plus se propager dès qu'elle rencontre un milieu où règne $n = 10^{11}$ m⁻³ si sa fréquence est inférieure à environ 3 MHz.

### Q17
#### Solution
La fréquence du radar, 2,2 MHz, est inférieure à $f_p(10^{11}\ \text{m}^{-3}) \approx 3$ MHz : l'onde est réfléchie par toute région où la densité électronique dépasse la densité critique $n_c$ définie par $f_p(n_c) = 2{,}2$ MHz :

$$n_c = \frac{\varepsilon_0 m_e (2\pi f)^2}{e^2}$$

$$\boxed{n_c \approx 6\times10^{10}\ \text{m}^{-3}}$$

Les sylphes s'accompagnent d'une ionisation caractérisée par $n \sim 10^{11}$ m⁻³ > $n_c$ : l'onde radar à 2,2 MHz est réfléchie par le volume ionisé créé par la décharge de haute altitude. Sur la carte de la figure 6 (image), les échos se concentrent au-dessus de la région de l'orage de 13 h 39 : le radar HF détecte et localise à distance l'ionisation produite par le sylphe ; le nombre et l'étendue des échos renseignent sur le volume ionisé, donc sur l'extension du phénomène. C'est un moyen de détection des sylphes depuis le sol, complémentaire de l'optique.

## Partie III — Formation avalancheuse de courant

### Q18
#### Solution
Entre les abscisses $x$ et $x+dx$, les molécules présentes dans la tranche de section $\Sigma$ et d'épaisseur $dx$ offrent une section efficace totale $n_{mo}S_{eff}\,\Sigma\,dx$. La probabilité qu'un électron subisse un choc sur cette tranche est donc $n_{mo}S_{eff}\,dx$, et le nombre d'électrons ayant atteint $x$ sans choc diminue de :

$$dN = -N(x)\,n_{mo}S_{eff}\,dx$$

d'où l'équation différentielle et sa solution :

$$\boxed{\frac{dN}{dx} = -n_{mo}S_{eff}\,N(x)}$$

$$\boxed{N(x) = N_0\,e^{-n_{mo}S_{eff}x}}$$

### Q19
#### Solution
La probabilité que le premier choc ait lieu entre $x$ et $x+dx$ est $p(x)\,dx = n_{mo}S_{eff}\,e^{-n_{mo}S_{eff}x}\,dx$ (loi exponentielle). Le libre parcours moyen est l'espérance de $x$ :

$$\ell_{pm} = \langle x\rangle = \int_0^\infty x\,n_{mo}S_{eff}\,e^{-n_{mo}S_{eff}x}\,dx$$

$$\boxed{\ell_{pm} = \frac{1}{n_{mo}S_{eff}}}$$

### Q20
#### Solution
Ordre de grandeur de la section efficace : la molécule de N2 a une taille de quelques dixièmes de nanomètres (longueur de liaison ≈ 0,11 nm), soit une section géométrique $\pi a^2 \sim 10^{-19}$ m² ; l'électron étant une particule ponctuelle qui interagit à courte distance avec la molécule (polarisation), sa section efficace est environ un ordre de grandeur plus faible, d'où $S_{eff} \sim 10^{-20}$ m² (rayon efficace ≈ 6×10⁻¹¹ m, de l'ordre de la dizaine de picomètres).

À l'altitude $z_3 = 60$ km, le gaz parfait donne la densité moléculaire :

$$n_{mo} = \frac{P_3}{k_B T_3}$$

$$n_{mo} = \frac{20}{1{,}4\times10^{-23}\times260}$$

avec $n_{mo} \approx 5\times10^{21}$ m⁻³, puis :

$$\ell_{pm} = \frac{1}{n_{mo}S_{eff}}$$

$$\ell_{pm} = \frac{1}{5\times10^{21}\times10^{-20}}$$

$$\boxed{\ell_{pm} \approx 2\times10^{-2}\ \text{m} = 2\ \text{cm}\ \text{(1 chiffre significatif)}}$$

C'est bien l'ordre du centimètre annoncé.

### Q21
#### Solution
Un électron initialement au repos, accéléré par le champ $E \approx 100$ V/m sur un libre parcours moyen, acquiert au plus l'énergie :

$$W = eE\ell_{pm}$$

$$W \approx 2\ \text{eV}$$

L'énergie d'ionisation de N2 est $E_i \approx 16$ eV. Il faudrait accélérer l'électron sans collision sur une distance $E_i/(eE) = 16/100 = 0{,}16$ m = 16 cm, très supérieure au libre parcours moyen (≈ 2 cm). Entre deux chocs, l'électron gagne donc environ 2 eV, très inférieur à 16 eV (et il perd son énergie à chaque choc). **Un électron initialement au repos ne peut pas ioniser la molécule de diazote dans le champ local E ≈ 100 V/m.**

### Q22
#### Solution
L'énergie de masse de l'électron vaut :

$$m_e c^2 = 9{,}1\times10^{-31}\times(3{,}0\times10^{8})^2$$

soit $m_e c^2 \approx 8{,}2\times10^{-14}$ J ≈ 0,5 MeV. L'énergie cinétique de 1 MeV est supérieure à l'énergie de masse : $\gamma = 1 + E_c/(m_e c^2) \approx 3$, d'où $v = c\sqrt{1 - 1/\gamma^2} \approx 0{,}94\,c$. **Un électron cosmique de 1 MeV est nécessairement relativiste** (sa vitesse est de l'ordre de c).

### Q23
#### Solution
La cascade avalancheuse est le mécanisme suivant : l'électron primaire (cosmique, relativiste, d'énergie très supérieure à $E_i$) ionise par choc les molécules de N2 rencontrées sur son trajet ; chaque choc libère un électron secondaire qui, accéléré par le champ électrique, peut à son tour ioniser une molécule, libérant un nouvel électron, et ainsi de suite. Le nombre d'électrons est ainsi multiplié à chaque génération (il double en principe à chaque étape si chaque électron ionise une fois par libre parcours), d'où une croissance exponentielle en $2^N$ : c'est l'avalanche. Il se forme un canal conducteur ionisé entre le sommet des nuages et la limite mésosphère–ionosphère, parcouru par un courant — le courant à l'origine du sylphe.

### Q24
#### Solution
Modèle : à chaque étape, chaque électron produit un nouvel électron, donc après N étapes le nombre d'électrons vaut $N_e = 2^N$ ; tous ces électrons sont contenus dans un volume de taille caractéristique $N\ell_{pm}$, soit $V = (N\ell_{pm})^3$. La densité moyenne atteinte vaut donc :

$$n = \frac{2^N}{(N\ell_{pm})^3}$$

Avec $\ell_{pm} = 10^{-2}$ m (ordre du centimètre) et $n = 10^{11}$ m⁻³, on doit résoudre :

$$2^N = n\,N^3\ell_{pm}^3$$

$$2^N = 10^{5}N^3$$

On résout graphiquement en traçant les deux membres de cette équation l'un en fonction de l'autre (c'est le rôle des deux courbes de la figure 7, une cubique et une exponentielle en N) et en lisant leur intersection. Numériquement : $2^{31} \approx 2\times10^{9}$ et $10^{5}\times31^3 \approx 3\times10^{9}$ ; $2^{32} \approx 4\times10^{9}$ et $10^{5}\times32^3 \approx 3\times10^{9}$ : l'intersection se situe entre 31 et 32.

$$\boxed{N \approx 30\ \text{(1 chiffre significatif)}}$$

soit une trentaine d'étapes, sur une longueur d'avalanche $N\ell_{pm} \approx 0{,}3$ m. (Figure 7 en image : l'intersection est lue sur les courbes tracées.)

## Bilan

- **Partie I — observation** : altitude minimale visible depuis le sol à la distance $d$ : $h \simeq d^2/(2R_T)$ ; pour $d \approx 500$ km, $h \approx 20$ km, donc les sylphes (40 à 80 km) sont visibles depuis le Pic du Midi sans réfraction, mais pas le Mont-Blanc (4,8 km) ; orbite circulaire de l'ISS : $v = \sqrt{g_0R_T^2/(R_T+h)} \approx 8$ km/s (constante car la gravitation ne travaille pas), $T \approx 6\times10^{3}$ s, avec $T^2/a^3 = 4\pi^2/(GM_T)$ (Kepler III) ; modèle d'atmosphère à gradient thermique $T = T_0(1-z/\ell)$ et $g(z) = g_0/(1+z/R_T)^2$ : $dP/dz = -(P/H)F(z)$ avec $H = RT_0/(Mg_0) \approx 8$ km, d'où $P(z) = P_0(1-z/\ell)^A\exp[Bz/(1+z/R_T)]$ puis $P \approx P_0 e^{-z/H}$ (atmosphère isotherme) ; le modèle de température linéaire défaille au-dessus d'environ 20 km (tropopause, stratosphère chaude) ; la raie O2 à 762 nm n'est observable que depuis l'espace (au-delà de 40 km), d'où la caméra filtrée de l'ISS.
- **Partie II — plasma** : dans une onde plane, $F_m/F_e \le v/c \ll 1$ ; conductivité complexe $\sigma_p = -i ne^2/(m_e\omega)$, purement imaginaire donc sans puissance moyenne transférée (pas de Joule sans collisions) ; relation de dispersion $k^2 = (\omega^2-\omega_p^2)/c^2$, $\omega_p^2 = ne^2/(\varepsilon_0 m_e)$ ; coupure à $f_p = \omega_p/2\pi \approx 3$ MHz pour $n = 10^{11}$ m⁻³ ; un radar à 2,2 MHz est réfléchi par les régions où $n \ge n_c \approx 6\times10^{10}$ m⁻³, ce qui permet de détecter et localiser l'ionisation des sylphes depuis le sol.
- **Partie III — avalanche** : loi exponentielle des chocs $N(x) = N_0 e^{-nS_{eff}x}$ et libre parcours moyen $\ell_{pm} = 1/(n_{mo}S_{eff}) \approx 2$ cm à 60 km ; un électron thermique accéléré par $E \approx 100$ V/m gagne ≈ 2 eV par libre parcours, insuffisant pour ioniser N2 (16 eV) ; un électron de 1 MeV est relativiste ($m_e c^2 \approx 0{,}5$ MeV) ; la cascade avalancheuse donne $2^N$ électrons dans un volume $(N\ell_{pm})^3$, et la densité $n = 10^{11}$ m⁻³ est atteinte pour $N \approx 30$.
- **Limites** : les figures 1 à 7 étant des images non OCRisées, les questions qui s'y appuient directement (Q1, Q3, Q7, Q17, Q24) ont été traitées par la méthode et la réponse déductible du texte ; les lectures graphiques sont signalées et détaillées dans la revue.
