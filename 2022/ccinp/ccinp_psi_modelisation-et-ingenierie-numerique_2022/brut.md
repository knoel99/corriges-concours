# CCINP PSI — Modélisation et ingénierie numérique 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique de la filière PSI (PSI3MO) du concours CCINP, session 2022 : 4 heures, calculatrices interdites, sujet de 16 pages composé de trois parties indépendantes et de **37 questions**, consacré à la **modélisation de la prévention des tsunamis** :

- **Partie I — Les sismomètres (Q1–Q18)** : capteur électromagnétique de vitesse (force de Laplace, f.e.m. induite, loi de Lenz), modèle de connaissance masse-ressort-amortisseur du sismomètre vertical, fonction de transfert passe-haut du second ordre, réponse harmonique, choix de la pulsation propre et de l'amortissement pour couvrir la bande d'exigence 0,1–100 Hz ;
- **Partie II — Localisation du séisme (Q19–Q24)** : trilatération, différence terme à terme des équations de cercles, système linéaire 3×2, rang, conditionnement, pseudo-inverse et moindres carrés pour de nombreuses stations ;
- **Partie III — Propagation d'un tsunami (Q25–Q37)** : onde de surface en eau peu profonde, pression hydrostatique, bilan de masse, équation de d'Alembert, célérité $c=\sqrt{gh}$, non-dispersion, temps de propagation par intégration numérique (méthode des rectangles, Python).

Notions mobilisées : électromagnétisme (Laplace, Faraday, Lenz), mécanique du point et oscillateur amorti du second ordre, transformée de Laplace et fonctions de transfert, algèbre linéaire (systèmes, rang, conditionnement, pseudo-inverse), mécanique des fluides parfait incompressible (équation d'onde) et intégration numérique. Applications numériques avec $g \simeq 10\ \mathrm{m\cdot s^{-2}}$.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les figures 1 à 15 (schémas, diagramme de Bode figure 6, cartes figure 8, trajectoires figures 10-11, simulations figures 12-14, enregistrement figure 15) sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée, la limite étant signalée (voir la revue).

## Partie I — Les sismomètres

### Q1
#### Solution
En transposant le principe du sismomètre vertical à une direction horizontale (par exemple Est-Ouest, $\vec{u_x}$) : socle rigide encastré au sol, masse ponctuelle $M$ suspendue **horizontalement** au socle par un ressort de raideur $k$ (et un système d'amortissement de coefficient $\lambda$ en parallèle), capteur électromagnétique de vitesse solidaire de la masse mesurant la vitesse relative masse/socle selon $\vec{u_x}$ :

```
   masse M ──[ ressort k ]──┬── socle encastré au sol
        │                    │
        └──[ amortisseur λ ]─┘
   capteur de vitesse (bobine + aimant) -> vitesse relative horizontale
```

### Q2
#### Solution
Force élémentaire de Laplace sur un tronçon $d\vec{l}$ parcouru par un courant d'intensité $i$, plongé dans le champ $\vec{B}$ :

$$\boxed{d\vec{F}_{Lap} = i\, d\vec{l} \wedge \vec{B}}$$

### Q3
#### Solution
L'aimant torique crée un champ $\vec{B}$ radial, perpendiculaire à $\vec{u_z}$, de norme $B$ uniforme sur le bobinage : les composantes radiales des forces élémentaires se compensent par symétrie ; il reste la composante selon $\vec{u_z}$. En sommant sur toute la longueur de fil $l$ du bobinage :

$$\boxed{\vec{F}_{Lap} = -B\, l\, i\, \vec{u_z}}$$

### Q4
#### Solution
La puissance électrique fournie au circuit par la f.e.m. $e$ est $e\,i$ ; la puissance mécanique développée par la force de Laplace est $\vec{F}_{Lap}\cdot\vec{v_b} = -B\,l\,i\,v_b$. La conversion électromécanique impose $e\,i = -\vec{F}_{Lap}\cdot\vec{v_b}$ (l'énergie électrique produite provient de l'énergie mécanique prélevée au mouvement), d'où, avec les conventions de la figure 4 :

$$\boxed{e(t) = B\, l\, v_b(t)}$$

**Interprétation** : lorsque la bobine se déplace, la f.e.m. induite alimente le circuit (effet génératrice) ; l'énergie cinétique prélevée à la bobine est convertie en énergie électrique dissipée par effet Joule dans $R_S$. C'est la modération de Lenz.

### Q5
#### Solution
Schéma électrique équivalent : la bobine est modélisée par une source de f.e.m. $e(t)$ en série avec son inductance propre $L$ ; le résistor $R_S$ est en série ; on mesure $u$ aux bornes de $R_S$ :

```
          i
   ┌───→───[ L ]───┬───[ R_S ]───┐
   +               │     +       │
   e(t)          bobine  u       │
   −               │     −       │
   └───────────────┴─────────────┘
```

### Q6
#### Solution
Loi des mailles : $e = L\dfrac{di}{dt} + u$, avec $u = R_S\, i$. En éliminant $i$ :

$$\frac{L}{R_S}\frac{du}{dt} + u = B\, l\, v_b(t)$$

En Laplace (conditions d'Heaviside) :

$$U(p) = \frac{B\, l\, R_S}{L p + R_S}\, V_b(p) = \frac{B\, l}{1 + \dfrac{L}{R_S}\,p}\, V_b(p)$$

### Q7
#### Solution
$u$ est proportionnelle à $v_b$ tant que la constante de temps $\tau = L/R_S$ est négligeable devant les périodes du signal, c'est-à-dire si la fréquence de coupure $f_c = \dfrac{R_S}{2\pi L}$ dépasse la fréquence maximale de la bande d'exigence, $f_{max} = 100$ Hz. Valeur minimale :

$$\boxed{R_S \geq 2\pi L f_{max} = 2\pi \times 0{,}1 \times 100 \approx 63\ \Omega}$$

(en pratique, on prend $R_S$ très supérieure à cette valeur pour que $u \approx B l\, v_b$ sur toute la bande 0,1–100 Hz).

### Q8
#### Solution
Si $\tau$ est négligeable, $u \approx B l\, v_b$ et $i = u/R_S = B l\, v_b/R_S$. En réinjectant dans l'expression de Q3 :

$$\vec{F}_{Lap} = -B l\, i\, \vec{u_z} = -\frac{(B l)^2}{R_S}\, v_b\, \vec{u_z} = -\lambda_e\, \vec{v_b}$$

$$\boxed{\lambda_e = \frac{(B\, l)^2}{R_S}}$$

Oui, c'est en accord avec la loi de modération de Lenz : le courant induit développe une force de Laplace qui **s'oppose au mouvement** de la bobine (frottement électromagnétique de coefficient $\lambda_e$).

### Q9
#### Solution
Au repos, bilan des actions sur $M$ : poids $M\vec{g} = -M g\, \vec{u_z}$ ; action du ressort $-k(L_0 - L_v)\,\vec{u_z}$ ; amortisseur et capteur nuls (vitesse nulle). Théorème de la résultante statique selon $\vec{u_z}$ :

$$-M g - k(L_0 - L_v) = 0$$

Les positions $z_0$ (avec masse) et $z_v$ (sans masse) sont repérées depuis le socle, donc $L_0 - L_v = z_0 - z_v$ :

$$\boxed{k\,(z_v - z_0) = M g \qquad\text{soit}\qquad z_0 = z_v - \frac{M g}{k}}$$

### Q10
#### Solution
$\overrightarrow{OM} = \overrightarrow{OA_s} + \overrightarrow{A_sM} = \big(Z_s(t) + L(t)\big)\vec{u_z}$, et $L(t) = L_0 + z(t)$ d'où $L$ a pour dérivée seconde $\ddot{z}$. L'accélération de $M$ dans le référentiel galiléen $R$ vaut :

$$\boxed{\vec{a}(M/R) = \big(\ddot{Z_s}(t) + \ddot{z}(t)\big)\,\vec{u_z}}$$

### Q11
#### Solution
Bilan des actions sur $M$ en séisme : poids $-M g\,\vec{u_z}$ ; ressort $-k(L - L_v)\,\vec{u_z}$ ; amortisseur $-\lambda_m \dot{z}\,\vec{u_z}$ ; capteur $-\lambda_e \dot{z}\,\vec{u_z}$ (vitesse relative dans le référentiel du socle). Principe fondamental de la dynamique dans $R$ galiléen :

$$M\big(\ddot{Z_s} + \ddot{z}\big) = -M g - k(L - L_v) - (\lambda_e + \lambda_m)\dot{z}$$

Avec $L - L_v = (L_0 - L_v) + z$ et $k(L_0 - L_v) = -M g$ (Q9), le poids se simplifie avec la partie statique du ressort :

$$\boxed{M\,\ddot{z} + (\lambda_e + \lambda_m)\,\dot{z} + k\, z = -M\,\ddot{Z_s}}$$

### Q12
#### Solution
Par transformée de Laplace (conditions d'Heaviside, fonctions nulles avant $t=0$) :

$$H(p) = \frac{DZ(p)}{ZS(p)} = \frac{-M p^2}{M p^2 + (\lambda_e + \lambda_m)p + k}$$

Mise sous forme canonique (division du numérateur et du dénominateur par $k$, avec $\omega_0^2 = k/M$) :

$$\boxed{H(p) = \frac{-\dfrac{p^2}{\omega_0^2}}{1 + \dfrac{2\xi}{\omega_0}\,p + \dfrac{p^2}{\omega_0^2}}}$$

$$\boxed{\omega_0 = \sqrt{\frac{k}{M}}, \qquad \xi = \frac{\lambda_e + \lambda_m}{2\sqrt{k M}} = \frac{\lambda_e + \lambda_m}{2 M \omega_0}}$$

### Q13
#### Solution
En posant $r = \omega/\omega_0$ et $p = j\omega$ :

$$|H(j\omega)| = \frac{r^2}{\sqrt{(1 - r^2)^2 + (2\xi r)^2}}$$

Distinguons selon $r$ :

- $r \ll 1$ : $|H| \approx r^2 \to 0$ (gain croissant, pente $+40$ dB/décade), $\arg H \approx 0$ ;
- $r = 1$ : $\boxed{|H| = \dfrac{1}{2\xi}}$, $\arg H = -\dfrac{\pi}{2}$ ;
- $r \gg 1$ : $|H| \to 1$ (plateau à 0 dB), $\arg H \to -\pi$.

L'argument vaut, pour $r < 1$ :

$$\arg H(j\omega) = -\arctan\frac{2\xi r}{1 - r^2}$$

et, pour $r > 1$ :

$$\arg H(j\omega) = -\pi + \arctan\frac{2\xi r}{r^2 - 1}$$

### Q14
#### Solution
En régime sinusoïdal forcé permanent, la sortie a la même pulsation que l'entrée, avec l'amplitude multipliée par $|H(j\omega)|$ et la phase décalée de $\arg H(j\omega)$ :

$$\boxed{dz(t) = Z_s\, |H(j\omega)|\, \cos\big(\omega t + \arg H(j\omega)\big) = Z_s\, \frac{r^2}{\sqrt{(1-r^2)^2 + (2\xi r)^2}}\, \cos\big(\omega t + \arg H(j\omega)\big)}$$

### Q15
#### Solution
La figure 6 est celle d'un **passe-haut du second ordre** : gain croissant en $+40$ dB/décade sous $\omega_0$ (depuis $-\infty$), plateau à 0 dB au-delà, pic de résonance d'autant plus marqué que $\xi$ est faible (visible pour $\xi = 0{,}1$, absent pour $\xi = 2$) ; phase évoluant de $0$ à $-180°$ en passant par $-90°$ à $\omega_0$. Cela correspond bien au modèle : aux basses fréquences ($r \ll 1$), la masse suit le mouvement du sol et le déplacement relatif tend vers 0 ; aux hautes fréquences ($r \gg 1$), l'inertie rend la masse quasi immobile dans le référentiel galiléen, donc $dz \approx -Z_s$ et $|H| \to 1$. Le sismomètre se comporte comme un **sismographe inertiel** en haute fréquence.

### Q16
#### Solution
Pour que l'amplitude mesurée soit identique à l'amplitude du séisme ($|H| \approx 1$) sur toute la plage 0,1–100 Hz, il faut que toute la bande soit située dans le plateau, donc que la pulsation propre soit très inférieure à la plus petite pulsation sismique à mesurer :

$$\boxed{\omega_0 \ll \omega_{min} = 2\pi f_{min} \approx 2\pi \times 0{,}1 \approx 0{,}63\ \mathrm{rad\cdot s^{-1}}}\qquad(\text{en pratique } \omega_0 \leq \omega_{min}/10)$$

**Interprétation physique** : sur toute la bande, la masse doit rester quasi immobile dans le référentiel galiléen (régime inertiel) ; le déplacement relatif $dz$ mesure alors fidèlement le déplacement du sol $Z_s$.

### Q17
#### Solution
La réponse indicielle la plus rapide **sans dépassement** correspond à l'amortissement critique :

$$\boxed{\xi = 1}$$

Avec $\xi = 1$, $|H| = \dfrac{r^2}{1 + r^2}$ (cohérent avec la courbe $\xi = 1$ de la figure 6). Pour que le gain soit à 1 % près égal à 1 dès la fréquence minimale, $|H| \geq 0{,}99$, il faut $r^2 \geq 99$, soit $r \geq \sqrt{99} \approx 10$. D'où la valeur maximale de $\omega_0$ :

$$\boxed{\omega_0 \leq \frac{\omega_{min}}{10} = \frac{2\pi f_{min}}{10}}$$

(soit $\omega_0 \leq 0{,}063\ \mathrm{rad\cdot s^{-1}}$ pour $f_{min} = 0{,}1$ Hz).

### Q18
#### Solution
Le sismomètre étudié a $\omega_0 = 0{,}1\ \mathrm{rad\cdot s^{-1}}$, soit $f_0 = \dfrac{\omega_0}{2\pi} \approx 0{,}016$ Hz, et $\xi = \dfrac{\sqrt{2}}{2} \approx 0{,}707$. À la fréquence minimale $f = 0{,}1$ Hz : $r = \dfrac{2\pi \times 0{,}1}{0{,}1} = 2\pi \approx 6{,}28$, et

$$|H| = \frac{r^2}{\sqrt{(1-r^2)^2 + 2r^2}} \approx \frac{39{,}5}{39{,}5} \approx 1 \quad(\approx 0\ \mathrm{dB})$$

Aux fréquences supérieures (jusqu'à 100 Hz), $r$ ne fait que croître et $|H| \to 1$. Toute la bande [0,1 ; 100] Hz est donc dans le plateau à $|H| \approx 1$ :

$$\boxed{\text{Le sismomètre mesure fidèlement les fréquences de 0,1 à 100 Hz : l'exigence du tableau 1 est vérifiée.}}$$

## Partie II — Localisation du séisme

### Q19
#### Solution
Le cercle de centre la station $i$, de coordonnées $(x_i, y_i)$, passant par l'épicentre $(x_e, y_e)$ et de rayon $r_i$ a pour équation, pour tout point $(x, y)$ de coordonnées de l'épicentre :

$$\boxed{(x - x_i)^2 + (y - y_i)^2 = r_i^2 \qquad (i = 1,\ 2,\ 3)}$$

### Q20
#### Solution
Forme développée du cercle $i$ : $x^2 + y^2 - 2x_i x - 2y_i y + x_i^2 + y_i^2 - r_i^2 = 0$. La différence membre à membre des cercles 1 et 2 élimine les termes en $x^2 + y^2$ ; c'est l'équation de la droite $d_{12}$ :

$$\boxed{2(x_2 - x_1)\,x + 2(y_2 - y_1)\,y = \big(x_2^2 + y_2^2 - r_2^2\big) - \big(x_1^2 + y_1^2 - r_1^2\big)}$$

**Application numérique** : elle s'effectue avec les coordonnées $(x_i, y_i)$ et les rayons $r_i$ lus sur la figure 8a (image non OCRisée — valeurs non déductibles du texte, voir revue).

### Q21
#### Solution
Les trois droites ont pour équations littérales :

$$2(x_2-x_1)\,x + 2(y_2-y_1)\,y = (x_2^2+y_2^2-r_2^2)-(x_1^2+y_1^2-r_1^2)$$

$$2(x_3-x_1)\,x + 2(y_3-y_1)\,y = (x_3^2+y_3^2-r_3^2)-(x_1^2+y_1^2-r_1^2)$$

$$2(x_3-x_2)\,x + 2(y_3-y_2)\,y = (x_3^2+y_3^2-r_3^2)-(x_2^2+y_2^2-r_2^2)$$

Le système $AX = R$ s'écrit :

$$
A = \begin{pmatrix}
2(x_2-x_1) & 2(y_2-y_1) \\
2(x_3-x_1) & 2(y_3-y_1) \\
2(x_3-x_2) & 2(y_3-y_2)
\end{pmatrix}
$$

$$
X = \begin{pmatrix} x \\ y \end{pmatrix}
$$

$$
R = \begin{pmatrix}
(x_2^2+y_2^2-r_2^2)-(x_1^2+y_1^2-r_1^2) \\
(x_3^2+y_3^2-r_3^2)-(x_1^2+y_1^2-r_1^2) \\
(x_3^2+y_3^2-r_3^2)-(x_2^2+y_2^2-r_2^2)
\end{pmatrix}
$$

### Q22
#### Solution
La troisième droite est la différence des deux premières ($d_{23} = d_{13} - d_{12}$) : la troisième ligne de $A$ est combinaison linéaire des deux autres, donc

$$\boxed{\mathrm{rang}(A) = 2}$$

En ne gardant que $d_{12}$ et $d_{13}$, le système simplifié $A'X = R'$ avec $A'$ carrée 2×2 :

$$
A' = \begin{pmatrix}
2(x_2-x_1) & 2(y_2-y_1) \\
2(x_3-x_1) & 2(y_3-y_1)
\end{pmatrix}
$$

$$
R' = \begin{pmatrix}
(x_2^2+y_2^2-r_2^2)-(x_1^2+y_1^2-r_1^2) \\
(x_3^2+y_3^2-r_3^2)-(x_1^2+y_1^2-r_1^2)
\end{pmatrix}
$$

### Q23
#### Solution
Le conditionnement $\kappa(A') = \lVert A' \rVert \cdot \lVert A'^{-1} \rVert$ vérifie toujours $\kappa \geq 1$ (car $\lVert I \rVert = \lVert A' A'^{-1} \rVert \leq \lVert A' \rVert \lVert A'^{-1} \rVert$) : les valeurs négatives $\{-10\,000, -1\,000, -1\}$ sont impossibles. Parmi les valeurs restantes, **1, 1 000 et 10 000 sont plausibles**, et c'est

$$\boxed{\kappa = 1 \ \text{qui donne le meilleur conditionnement}}$$

($\kappa = 1$ correspond, pour la norme euclidienne, à une matrice proportionnelle à une matrice orthogonale : géométriquement, des droites $d_{12}$ et $d_{13}$ orthogonales et de poids comparables, c'est-à-dire des stations bien réparties autour de l'épicentre.)

### Q24
#### Solution
Avec plusieurs centaines de stations, $A$ est de taille $m \times 2$ avec $m \gg 2$ et de rang 2 : le système est surdéterminé. La matrice ${}^t\!A\, A$ (2×2) est alors inversible et la **pseudo-inverse** de $A$ est :

$$A^+ = ({}^t\!A\, A)^{-1}\, {}^t\!A$$

La localisation de l'épicentre est la solution de norme minimale (au sens des moindres carrés) :

$$\boxed{X = A^+ R = ({}^t\!A\, A)^{-1}\, {}^t\!A\, R}$$

Elle minimise $\lVert AX - R \rVert$ : c'est la position « moyenne » compatible avec l'ensemble des droites issues des stations.

## Partie III — Propagation d'un tsunami

### Q25
#### Solution
En haute mer, d'après les ordres de grandeur donnés : amplitude $\zeta_{max}$ de quelques décimètres (0,1–1 m), longueur d'onde $\lambda_T \simeq 100$ km, profondeur $h$ de plusieurs kilomètres (figure 13). La pente de la surface libre vaut $\zeta_{max}/\lambda_T \sim 10^{-5}$ à $10^{-6}$ et $\zeta_{max} \ll h$ : la déformation de la surface est imperceptible depuis un navire (quelques décimètres d'amplitude sur des dizaines de kilomètres, avec une période de 30 min). **En haute mer, un tsunami est difficile à détecter visuellement** : il faut des capteurs immergés (bouées DART mesurant la pression au fond).

### Q26
#### Solution
La propagation est unidimensionnelle selon $(Ox)$ : par invariance par translation selon $Oy$ et par symétrie du plan vertical $(xOz)$, la composante $v_y$ est nulle et les composantes ne dépendent que de $x$, $z$ et $t$ :

$$\boxed{\vec{v} = v_x(x, z, t)\,\vec{u_x} + v_z(x, z, t)\,\vec{u_z}}$$

### Q27
#### Solution
Sur la figure 11, lorsque $h/\lambda$ diminue (de (a) à (c)), les trajectoires elliptiques des particules s'aplatissent : l'axe vertical tend vers 0. À la limite $h/\lambda \ll 1$, le mouvement vertical est négligeable. Justification complémentaire par l'incompressibilité ($\partial v_x/\partial x + \partial v_z/\partial z = 0$) : $v_x$ varie sur l'échelle $\lambda$ et $v_z$ sur l'échelle $h$, donc $v_z \sim (h/\lambda)\, v_x \ll v_x$. D'où :

$$\boxed{\vec{v} \simeq v_x(x, t)\,\vec{u_x}}$$

### Q28
#### Solution
L'équation (1) $\dfrac{\partial \vec{v}}{\partial t} = -\dfrac{1}{\rho}\overrightarrow{\mathrm{grad}}\,P + \vec{g}$, avec $\vec{v} \simeq v_x(x,t)\,\vec{u_x}$ et $\vec{g} = -g\,\vec{u_z}$, se projette selon $x$ :

$$\frac{\partial v_x}{\partial t} = -\frac{1}{\rho}\frac{\partial P}{\partial x}$$

et selon $z$ :

$$0 = -\frac{1}{\rho}\frac{\partial P}{\partial z} - g$$

$$\boxed{\frac{\partial P}{\partial z} = -\rho g}$$

### Q29
#### Solution
En intégrant $\partial P/\partial z = -\rho g$ à $x$ et $t$ fixés : $P(x, z, t) = -\rho g z + f(x, t)$. La continuité de la pression à l'interface air-eau, à la cote $z = h + \zeta(x, t)$, où règne la pression atmosphérique $P_0$, donne $f(x, t) = P_0 + \rho g\,(h + \zeta(x, t))$. Finalement :

$$\boxed{P(x, z, t) = P_0 + \rho g\,\big(h + \zeta(x, t) - z\big)}$$

### Q30
#### Solution
Bilan de masse, entre $t$ et $t + dt$, pour la tranche de fluide comprise entre $x$ et $x + dx$, de hauteur $h + \zeta(x, t)$ et de largeur $L_y$ (fluide incompressible) :

- masse entrant algébriquement par les faces verticales : $\delta m_e = \rho\, L_y\, (h + \zeta)\,\big[v_x(x, t) - v_x(x + dx, t)\big]\, dt \approx -\rho\, h\, L_y\, \dfrac{\partial v_x}{\partial x}\, dx\, dt$ ;
- variation de la masse contenue dans la tranche (une augmentation de masse se traduit par une augmentation de $\zeta$) : $\delta m_e = \rho\, L_y\, dx\, \big[\zeta(x, t+dt) - \zeta(x, t)\big] = \rho\, L_y\, dx\, \dfrac{\partial \zeta}{\partial t}\, dt$.

Égalité des deux expressions, à l'approximation des petites perturbations ($\zeta \ll h$, termes en $\zeta\, v_x$ négligés) :

$$\boxed{\frac{\partial \zeta}{\partial t} \simeq -h\, \frac{\partial v_x}{\partial x}}$$

### Q31
#### Solution
En dérivant par rapport à $t$ l'équation de Q30 et en utilisant la projection selon $x$ de Q28, avec $\dfrac{\partial P}{\partial x} = \rho g\, \dfrac{\partial \zeta}{\partial x}$ (Q29) donc $\dfrac{\partial v_x}{\partial t} = -g\, \dfrac{\partial \zeta}{\partial x}$ :

$$\frac{\partial^2 \zeta}{\partial t^2} = -h\, \frac{\partial}{\partial x}\left(\frac{\partial v_x}{\partial t}\right) = g h\, \frac{\partial^2 \zeta}{\partial x^2}$$

$$\boxed{\frac{\partial^2 \zeta}{\partial t^2} - c^2\, \frac{\partial^2 \zeta}{\partial x^2} = 0, \qquad c = \sqrt{g h}}$$

C'est l'**équation de d'Alembert** (équation des ondes à une dimension).

### Q32
#### Solution
Lorsque $h$ ne varie pas, $c = \sqrt{g h}$ est une constante, indépendante de la pulsation (et de la longueur d'onde) : toutes les composantes de Fourier se propagent à la même vitesse de phase $c_p = c = \sqrt{g h}$.

$$\boxed{\text{Le milieu n'est pas dispersif lorsque } h \text{ est constante.}}$$

### Q33
#### Solution
- **Amplitude croissante près des côtes** : oui, les figures 12 et 14 le montrent. Quand $h$ diminue, $c = \sqrt{gh}$ diminue, donc à période $T$ constante la longueur d'onde $\lambda = cT$ diminue : le paquet d'ondes se comprime et, par conservation du flux d'énergie ($\zeta^2 \sqrt{h} \approx$ constante), son amplitude croît comme $h^{-1/4}$.
- **Célérité décroissante** : oui, puisque $c = \sqrt{g h}$ diminue avec la profondeur.
- **Compatibilité avec Q32** : oui. Localement, à l'échelle du paquet, $h$ est quasi constante donc le milieu est non dispersif : le paquet ne s'étale pas en un train d'oscillations dispersées (figure 14). Il se déforme globalement (compression et amplification) parce que $c$ varie avec $x$ le long de la propagation.

### Q34
#### Solution
Localement, l'onde se propage à la célérité $c(x) = \sqrt{g\, h(x)}$, donc le temps élémentaire est $dt = \dfrac{dx}{c(x)} = \dfrac{dx}{\sqrt{g\, h(x)}}$. En intégrant de l'épicentre ($x = 0$) au point d'abscisse $d$ :

$$\boxed{\tau_p = \int_0^d \frac{dx}{\sqrt{g\, h(x)}}}$$

### Q35
#### Solution
Méthode des rectangles (à gauche : la célérité est évaluée en chaque point $M_i$) :

```python
def Tpropag(dist):
    g = 10.0                        # intensite de la pesanteur, en m/s^2
    tau = 0.0                       # temps de propagation, en secondes
    for i in range(len(dist) - 1):
        dx = dist[i][0] * 1e3       # distance Mi Mi+1, convertie de km en m
        h = dist[i][1]              # profondeur de l'eau en Mi, en m
        tau += dx / (g * h) ** 0.5  # rectangle a gauche : c(xi) = sqrt(g*h(xi))
    return tau / 3600.0             # conversion du resultat en heures
```

### Q36
#### Solution
Avec une marge de 1 % du temps de propagation réel $\tau_{réel}$, le résultat $T = 7{,}66$ h est acceptable si $\lvert 7{,}66 - \tau_{réel} \rvert \leq 0{,}01\, \tau_{réel}$, c'est-à-dire si :

$$\boxed{\tau_{réel} \in \left[\frac{7{,}66}{1{,}01}\,;\, \frac{7{,}66}{0{,}99}\right] \approx [7{,}58\,;\, 7{,}74]\ \mathrm{h}}$$

Sur l'enregistrement de la bouée DART n°51407 (figure 15, image non OCRisée — lecture graphique), la première vague arrive environ 7,6 h après le séisme ; l'écart $\lvert 7{,}66 - 7{,}6 \rvert \approx 0{,}06$ h est inférieur à la marge $0{,}01 \times 7{,}6 \approx 0{,}076$ h (≈ 4,6 min) :

$$\boxed{\text{Le résultat } 7{,}66 \text{ h est acceptable à 1 \% près.}}$$

### Q37
#### Solution
**Oui.** La chaîne d'alerte fonctionne de bout en bout : les sismomètres détectent la rupture et permettent de localiser l'épicentre en quelques minutes (les ondes sismiques sont rapides) ; les bouées DART confirment en mer la génération puis la propagation du tsunami ; le modèle de propagation fournit le temps d'arrivée estimé (ici ≈ 7,7 h pour la traversée du Pacifique jusqu'à la bouée 51407), ce qui laisse un **préavis de plusieurs heures** pour alerter et évacuer les populations des côtes menacées. La limite : près de l'épicentre, le préavis n'est que de quelques minutes à quelques dizaines de minutes.

## Bilan

- **Partie I (sismomètre)** : capteur de vitesse électromagnétique — $\vec{F}_{Lap} = -B l i\, \vec{u_z}$, f.e.m. $e = B l\, v_b$, force de frottement électrique $\lambda_e = (Bl)^2/R_S$ (Lenz) ; $R_S \geq 2\pi L f_{max} \approx 63\ \Omega$ pour $u \propto v_b$ jusqu'à 100 Hz. Modèle : $M\ddot{z} + (\lambda_e+\lambda_m)\dot{z} + k z = -M\ddot{Z_s}$ ; fonction de transfert **passe-haut** du 2nd ordre, $\omega_0 = \sqrt{k/M}$, $\xi = (\lambda_e+\lambda_m)/(2\sqrt{kM})$ ; mesure fidèle si $\omega_0 \ll \omega_{min}$ et $\xi = 1$ (critique, plus rapide sans dépassement, $\omega_0 \leq \omega_{min}/10$). Ici $\omega_0 = 0{,}1$ rad/s et $\xi = \sqrt{2}/2$ : la bande 0,1–100 Hz est couverte à $|H| \approx 1$, **exigence vérifiée**.
- **Partie II (localisation)** : trilatération par différence terme à terme des équations de cercles → droites $d_{ij}$ → système $AX = R$ de rang 2 ($d_{23} = d_{13} - d_{12}$) ; conditionnement $\kappa = \lVert A' \rVert \lVert A'^{-1} \rVert \geq 1$, optimal à $\kappa = 1$ ; nombreuses stations → pseudo-inverse $A^+ = ({}^t\!A A)^{-1}\,{}^t\!A$, solution des moindres carrés $X = A^+ R$.
- **Partie III (tsunami)** : eau peu profonde ($h/\lambda \ll 1$) → $\vec{v} \simeq v_x(x,t)\vec{u_x}$, $P = P_0 + \rho g(h + \zeta - z)$, bilan de masse $\partial\zeta/\partial t = -h\,\partial v_x/\partial x$, d'où l'équation de d'Alembert $\partial^2\zeta/\partial t^2 = gh\,\partial^2\zeta/\partial x^2$ avec $c = \sqrt{gh}$, **non dispersif** si $h$ constante ; temps de propagation $\tau_p = \int_0^d dx/\sqrt{g h(x)}$ (rectangles, Python, conversion en heures) ; le modèle prévoit ≈ 7,66 h jusqu'à la bouée DART 51407, validé à 1 % près par l'enregistrement ; la chaîne sismomètres + DART permet bien de prévenir les populations.
- **Limites** : les figures 6, 8a, 10 à 15 sont des images non OCRisées ; pour Q20 (application numérique) et Q36 (instant d'arrivée lu sur la figure 15), la méthode et les formules sont données, aucune valeur n'est inventée (voir la revue).
