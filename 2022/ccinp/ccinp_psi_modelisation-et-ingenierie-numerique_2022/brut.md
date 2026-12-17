# CCINP PSI — Modélisation et ingénierie numérique 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/364f38a973951791d168daf100ae6ef7ad801064#diff-bb4467ef36191c9cb275df81c9e7a44328a66d7e9495dc8bc9673595c90a9b37) |

## Présentation du sujet

Épreuve spécifique de la filière PSI (PSI3MO) du concours CCINP, session 2022 : 4 heures, calculatrices interdites, sujet de 16 pages composé de trois parties indépendantes et de **37 questions**, consacré à la **modélisation de la prévention des tsunamis** :

- **Partie I — Les sismomètres (Q1–Q18)** : capteur électromagnétique de vitesse (force de Laplace, f.e.m. induite, loi de Lenz), modèle de connaissance masse-ressort-amortisseur du sismomètre vertical, fonction de transfert passe-haut du second ordre, réponse harmonique, choix de la pulsation propre et de l'amortissement pour couvrir la bande d'exigence 0,1–100 Hz ;
- **Partie II — Localisation du séisme (Q19–Q24)** : trilatération, différence terme à terme des équations de cercles, système linéaire 3×2, rang, conditionnement, pseudo-inverse et moindres carrés pour de nombreuses stations ;
- **Partie III — Propagation d'un tsunami (Q25–Q37)** : onde de surface en eau peu profonde, pression hydrostatique, bilan de masse, équation de d'Alembert, célérité $c=\sqrt{gh}$, non-dispersion, temps de propagation par intégration numérique (méthode des rectangles, Python).

Notions mobilisées : électromagnétisme (Laplace, Faraday, Lenz), mécanique du point et oscillateur amorti du second ordre, transformée de Laplace et fonctions de transfert, algèbre linéaire (systèmes, rang, conditionnement, pseudo-inverse), mécanique des fluides parfaits incompressibles (équation d'onde) et intégration numérique. Applications numériques avec $g \simeq 10\ \mathrm{m\cdot s^{-2}}$.

## Partie I — Les sismomètres

### Q1
#### Solution
La masse $M$ coulisse sans frottement selon l'axe horizontal $\vec{u_x}$ (Est-Ouest, par exemple). Le guide, fixé au socle, compense le poids. Le ressort et l'amortisseur travaillent en parallèle selon cet axe. La bobine, liée à $M$, se déplace devant l'aimant fixé au socle. Le capteur mesure ainsi la vitesse horizontale relative.

```text
              déplacement horizontal ↔
              ┌────[ ressort k ]────┐
   masse M ───┤                     ├── socle fixé au sol
              └──[ amortisseur λ ]──┘
   bobine sur M                     aimant sur le socle
   ═══════════ guide horizontal solidaire du socle ═══════
```

### Q2
#### Solution
Force élémentaire de Laplace sur un tronçon $d\vec{l}$ parcouru par un courant d'intensité $i$, plongé dans le champ $\vec{B}$ :

$$\boxed{d\vec{F}_{Lap} = i\, d\vec{l} \wedge \vec{B}}$$

### Q3
#### Solution
Dans le sens du courant indiqué sur la figure 4, $d\vec{l}=dl\,\vec{u}_\theta$ et $\vec{B}=B\,\vec{u}_r$. Comme $\vec{u}_\theta\wedge\vec{u}_r=-\vec{u}_z$, chaque force élémentaire est axiale et vaut $-iB\,dl\,\vec{u}_z$. On somme sur la longueur $l$ du bobinage.

$$\boxed{\vec{F}_{Lap} = -B\, l\, i\, \vec{u_z}}$$

### Q4
#### Solution
La puissance électrique fournie au circuit par la f.e.m. $e$ est $e\,i$ ; la puissance mécanique développée par la force de Laplace est $\vec{F}_{Lap}\cdot\vec{v_b} = -B\,l\,i\,v_b$. La conversion électromécanique impose $e\,i = -\vec{F}_{Lap}\cdot\vec{v_b}$ (l'énergie électrique produite provient de l'énergie mécanique prélevée au mouvement), d'où, avec les conventions de la figure 4 :

$$\boxed{e(t) = B\, l\, v_b(t)}$$

**Interprétation**. Les puissances opposées traduisent une conversion électromécanique sans perte au niveau du couplage. Dans le circuit, la puissance fournie sert à la fois à l'effet Joule et à la variation de l'énergie magnétique de la bobine.

$$e i=R_S i^2+\frac{d}{dt}\left(\frac{L i^2}{2}\right)$$

### Q5
#### Solution
Schéma électrique équivalent : la bobine est modélisée par une source de f.e.m. $e(t)$ en série avec son inductance propre $L$ ; le résistor $R_S$ est en série ; on mesure $u$ aux bornes de $R_S$ :

```text
             i →
    ┌──────[ L ]────────┐
    +                   +
  ( e )              [ R_S ]  u
    −                   −
    └───────────────────┘
```

### Q6
#### Solution
Loi des mailles : $e = L\dfrac{di}{dt} + u$, avec $u = R_S\, i$. En éliminant $i$ :

$$\frac{L}{R_S}\frac{du}{dt} + u = B\, l\, v_b(t)$$

En Laplace (conditions d'Heaviside) :

$$U(p) = \frac{B\, l\, R_S}{L p + R_S}\, V_b(p) = \frac{B\, l}{1 + \dfrac{L}{R_S}\,p}\, V_b(p)$$

### Q7
#### Solution
D'après Q6, avec $L=100\ \mathrm{mH}=0{,}1\ \mathrm{H}$, le rapport des amplitudes complexes est

$$\frac{\underline{U}}{\underline{V}_b}=\frac{Bl}{1+j\omega L/R_S}.$$

Pour placer la coupure $f_c=R_S/(2\pi L)$ au moins à $f_{\max}=100\ \mathrm{Hz}$, il faut $R_S\geq 2\pi L f_{\max}=20\pi\ \Omega$. À l'égalité, le gain à 100 Hz est encore divisé par $\sqrt{2}$ et le déphasage vaut $-45^\circ$.

Pour que $u(t)\simeq Bl\,v_b(t)$ sur toute la bande, il faut rendre le terme inductif négligeable, donc

$$\boxed{R_S\gg 2\pi L f_{\max}\simeq 63\ \Omega}.$$

Sans tolérance sur le gain et la phase, il n'y a pas de minimum unique. Par exemple, le choix $2\pi f_{\max}L/R_S\leq 0{,}1$ conduit à $R_S\geq 200\pi\ \Omega$, soit environ $630\ \Omega$.

### Q8
#### Solution
Si $\tau=L/R_S$ est négligeable, $u \approx B l\, v_b$ et $i = u/R_S \simeq B l\, v_b/R_S$. En réinjectant dans l'expression de Q3 :

$$\vec{F}_{Lap} = -B l\, i\, \vec{u_z} \simeq -\frac{(B l)^2}{R_S}\, v_b\, \vec{u_z} = -\lambda_e\, \vec{v_b}$$

$$\boxed{\lambda_e = \frac{(B\, l)^2}{R_S}}$$

Oui, c'est en accord avec la loi de modération de Lenz : le courant induit développe une force de Laplace qui **s'oppose au mouvement** de la bobine (frottement électromagnétique de coefficient $\lambda_e$).

### Q9
#### Solution
Au repos, le poids $-Mg\,\vec{u}_z$ et la traction du ressort $k(L_0-L_v)\,\vec{u}_z$ s'exercent sur $M$. Les forces de l'amortisseur et du capteur sont nulles. La projection du théorème de la résultante statique sur $\vec{u}_z$ donne

$$-Mg+k(L_0-L_v)=0.$$

La figure 5 donne $L_0=h-z_0$ et $L_v=h-z_v$, donc $L_0-L_v=z_v-z_0$.

$$\boxed{k\,(z_v-z_0)=Mg}$$

On en déduit $z_0=z_v-Mg/k$.

### Q10
#### Solution
La cote de $M$ par rapport au socle est $z(t)=h-L(t)$. Son déplacement par rapport à l'équilibre est donc $d_z(t)=z(t)-z_0=L_0-L(t)$. Dans le référentiel galiléen $R$, la cote de $M$ est $Z_s(t)+z(t)$. On en déduit

$$\boxed{\vec{a}(M/R)=\big(\ddot Z_s+\ddot d_z\big)\,\vec{u}_z=\big(\ddot Z_s-\ddot L\big)\,\vec{u}_z}.$$

### Q11
#### Solution
Les projections des forces sur $\vec{u}_z$ sont $-Mg$ pour le poids et $k(L-L_v)$ pour le ressort.

L'amortisseur et le capteur exercent respectivement $-\lambda_m\dot d_z$ et $-\lambda_e\dot d_z$, car la vitesse relative est $\dot d_z$.

Le principe fondamental de la dynamique dans $R$ donne

$$M(\ddot Z_s+\ddot d_z)=-Mg+k(L-L_v)-(\lambda_e+\lambda_m)\dot d_z.$$

Avec $L-L_v=(L_0-L_v)-d_z$ et $k(L_0-L_v)=Mg$ (Q9), le poids se compense avec la partie statique de la force du ressort.

$$\boxed{M\ddot d_z+(\lambda_e+\lambda_m)\dot d_z+k d_z=-M\ddot Z_s}$$

### Q12
#### Solution
Par transformée de Laplace (conditions d'Heaviside, fonctions nulles avant $t=0$) :

$$H(p) = \frac{D_Z(p)}{Z_S(p)} = \frac{-M p^2}{M p^2 + (\lambda_e + \lambda_m)p + k}$$

Mise sous forme canonique (division du numérateur et du dénominateur par $k$, avec $\omega_0^2 = k/M$) :

$$\boxed{H(p) = \frac{-\dfrac{p^2}{\omega_0^2}}{1 + \dfrac{2\xi}{\omega_0}\,p + \dfrac{p^2}{\omega_0^2}}}$$

$$\boxed{\omega_0 = \sqrt{\frac{k}{M}}}$$

$$\boxed{\xi = \frac{\lambda_e + \lambda_m}{2\sqrt{k M}} = \frac{\lambda_e + \lambda_m}{2 M \omega_0}}$$

### Q13
#### Solution
Pour $r=\omega/\omega_0>0$, on remplace $p$ par $j\omega$ dans la fonction de transfert de Q12.

$$H(j\omega)=\frac{r^2}{1-r^2+2j\xi r}$$

$$|H(j\omega)| = \frac{r^2}{\sqrt{(1 - r^2)^2 + (2\xi r)^2}}$$

Distinguons selon $r$ :

- $r \ll 1$ : $|H| \approx r^2 \to 0$ (gain croissant, pente $+40$ dB/décade), $\arg H \approx 0$ ;
- $r = 1$ : $\boxed{|H| = \dfrac{1}{2\xi}}$, $\arg H = -\dfrac{\pi}{2}$ ;
- $r \gg 1$ : $|H| \to 1$ (plateau à 0 dB), $\arg H \to -\pi$.

À $r=0$, le gain est nul et la phase n'est pas définie. Pour $0<r<1$, la partie réelle du dénominateur est positive.

$$\arg H(j\omega) = -\arctan\frac{2\xi r}{1 - r^2}$$

et, pour $r > 1$ :

$$\arg H(j\omega) = -\pi + \arctan\frac{2\xi r}{r^2 - 1}$$

### Q14
#### Solution
En régime sinusoïdal forcé permanent, la sortie a la même pulsation que l'entrée, avec l'amplitude multipliée par $|H(j\omega)|$ et la phase décalée de $\arg H(j\omega)$ :

$$\boxed{d_z(t) = Z_s\, |H(j\omega)|\, \cos\big(\omega t + \arg H(j\omega)\big)}$$

### Q15
#### Solution
La figure 6 est celle d'un **passe-haut du second ordre** : pente asymptotique de $+40$ dB/décade à basse fréquence, plateau à 0 dB à haute fréquence, pic de résonance d'autant plus marqué que $\xi$ est faible (visible pour $\xi = 0{,}1$, absent pour $\xi = 2$).

La phase évolue de $0$ à $-180^\circ$ en passant par $-90^\circ$ à $\omega_0$.

Aux basses fréquences ($r \ll 1$), la masse suit le mouvement du sol et le déplacement relatif tend vers 0. Aux hautes fréquences ($r \gg 1$), l'inertie rend la masse quasi immobile dans le référentiel galiléen, donc $d_z \approx -Z_s(t)$ et $|H| \to 1$. Le sismomètre se comporte comme un **sismographe inertiel** en haute fréquence.

### Q16
#### Solution
Pour que l'amplitude mesurée soit identique à l'amplitude du séisme ($|H| \approx 1$) sur toute la plage 0,1–100 Hz, il faut que toute la bande soit située dans le plateau, donc que la pulsation propre soit très inférieure à la plus petite pulsation sismique à mesurer :

$$\boxed{\omega_0 \ll \omega_{min} = 2\pi f_{min} \approx 2\pi \times 0{,}1 \approx 0{,}63\ \mathrm{rad\cdot s^{-1}}}$$

**Interprétation physique** : sur toute la bande, la masse doit rester quasi immobile dans le référentiel galiléen (régime inertiel) ; le déplacement relatif $d_z(t)\simeq -Z_s(t)$ restitue alors l'amplitude des déplacements du sol.

### Q17
#### Solution
Pour un **échelon d'accélération du sol**, la Q11 donne un second ordre de numérateur constant. À $\omega_0$ fixée, le régime le plus rapide sans dépassement est le régime critique

$$\boxed{\xi=1}.$$

En effet, pour $0<\xi<1$, la réponse oscille autour de sa valeur finale. Pour $\xi\geq 1$, le pôle le plus lent vaut $-\omega_0/(\xi+\sqrt{\xi^2-1})$. Sa valeur absolue est maximale pour $\xi=1$.

L'énoncé ne précise pas la nature de l'échelon. Pour un **échelon unité de déplacement** appliqué à $H$, on obtient

$$D_Z(p)=-\frac{p}{p^2+2\xi\omega_0p+\omega_0^2}.$$

Pour $\xi>0$, les pôles sont à partie réelle strictement négative. La réponse tend vers zéro et le théorème de la valeur initiale donne $d_z(0^+)=\lim_{p\to+\infty}pD_Z(p)=-1$. Or, par définition de la transformée de Laplace,

$$\int_0^{+\infty} d_z(t)\,dt=D_Z(0)=0.$$

La réponse prend donc aussi des valeurs positives. **Aucun amortissement ne permet alors de revenir à zéro sans le franchir.**

Pour $\xi=1$, la figure 6 situe le début du plateau à 0 dB vers $r\simeq 10$. En effet, $|H|=r^2/(1+r^2)$ vaut alors $100/101$. Le rapport $r$ est minimal à la fréquence la plus basse à mesurer. On obtient ainsi une **borne supérieure** sur $\omega_0$, sans minimum imposé par la bande.

$$\boxed{\omega_0\lesssim\frac{2\pi f_{\min}}{10}\simeq 0{,}063\ \mathrm{rad\cdot s^{-1}}}$$

À titre d'exemple, si l'on tolère 1 % d'écart sur l'amplitude, $|H|\geq 0{,}99$ équivaut à $r\geq \sqrt{99}$, en accord avec cette lecture. Le tableau 1 ne fixe pas de tolérance.

### Q18
#### Solution
Le sismomètre étudié a $\omega_0 = 0{,}1\ \mathrm{rad\cdot s^{-1}}$, soit $f_0 = \dfrac{\omega_0}{2\pi} \approx 0{,}016$ Hz, et $\xi = \dfrac{\sqrt{2}}{2} \approx 0{,}707$. À la fréquence minimale $f = 0{,}1$ Hz : $r = \dfrac{2\pi \times 0{,}1}{0{,}1} = 2\pi \approx 6{,}28$.

$$|H|=\frac{r^2}{\sqrt{1+r^4}}=\frac{1}{\sqrt{1+r^{-4}}}.$$

Ce module croît avec $r$. À $r=2\pi$, il vaut déjà environ $0{,}9997$. L'écart en amplitude reste donc inférieur à $0{,}04\,\%$ jusqu'à 100 Hz.

**L'exigence du tableau 1 est vérifiée en amplitude sur toute la bande de 0,1 à 100 Hz**, dans l'approximation du capteur instantané admise en Q7.

## Partie II — Localisation du séisme

### Q19
#### Solution
Pour la station $i$, le cercle est l'ensemble des points $(x,y)$ situés à la distance mesurée $r_i$ de $(x_i,y_i)$. Avec les incertitudes de mesure, les trois cercles ne passent pas nécessairement par un même point.

$$\boxed{(x-x_i)^2+(y-y_i)^2=r_i^2\quad (i\in\{1,2,3\})}$$

### Q20
#### Solution
Forme développée du cercle $i$ : $x^2 + y^2 - 2x_i x - 2y_i y + x_i^2 + y_i^2 - r_i^2 = 0$. La différence membre à membre des cercles 1 et 2 élimine les termes en $x^2 + y^2$ ; c'est l'équation de la droite $d_{12}$ :

$$\boxed{2(x_2 - x_1)\,x + 2(y_2 - y_1)\,y = \big(x_2^2 + y_2^2 - r_2^2\big) - \big(x_1^2 + y_1^2 - r_1^2\big)}$$

Sur la figure 8a, les tirets donnent $(x_1,y_1,r_1)=(2,5,5)$ et le trait mixte $(x_2,y_2,r_2)=(5,10,4)$. Les deux équations développées sont donc

$$\begin{aligned}
C_1 &\colon x^2+y^2-4x-10y+4=0,\\
C_2 &\colon x^2+y^2-10x-20y+109=0.
\end{aligned}$$

En soustrayant la seconde à la première, on trouve

$$\boxed{d_{12}\colon 6x+10y=105}.$$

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
Dans le système augmenté $(A\mid R)$, la troisième ligne est la différence de la deuxième et de la première. Elle est donc redondante. D'après la figure 8a, la station 3 est en $(10,6)$. Le déterminant formé par les deux premières lignes de $A$ vaut

$$\begin{vmatrix}6&10\\16&2\end{vmatrix}=12-160=-148\ne 0.$$

Les deux premières lignes sont donc indépendantes, ce qui traduit le non-alignement des trois stations.

$$\boxed{\mathrm{rang}(A) = 2}$$

On garde les équations de $d_{12}$ et $d_{13}$. On obtient le système $A'X=R'$ avec une matrice carrée d'ordre 2.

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
On utilise la majoration annoncée par le sujet pour $R\ne 0$. Il faut en général lire une inégalité à la place de l'égalité imprimée,

$$\frac{\|\delta X\|}{\|X\|}\leq\kappa(A')\frac{\|\delta R\|}{\|R\|},$$

où $\kappa(A')=\|A'\|\,\|(A')^{-1}\|$.

Prenons $\delta R=\varepsilon R$ avec $\varepsilon>0$. Comme $A'$ est inversible, $A'\delta X=\varepsilon A'X$ entraîne $\delta X=\varepsilon X$.

Les deux erreurs relatives valent donc $\varepsilon$, d'où $\varepsilon\leq\kappa(A')\varepsilon$.

Ainsi $\kappa(A')\geq 1$. Les valeurs négatives sont exclues. Parmi les valeurs proposées, **1, 1 000 et 10 000 sont plausibles** pour un conditionnement. La plus petite donne la meilleure garantie sur l'erreur relative.

$$\boxed{\kappa=1\ \text{est optimal}}$$

Un grand conditionnement indique qu'une forte amplification des erreurs est possible. Elle dépend de la perturbation du second membre $R$.

### Q24
#### Solution
Pour chacune des $m$ paires de stations retenues, on forme une ligne de $A$ et la composante correspondante de $R$ comme en Q21. Si ces paires comprennent deux directions non parallèles, $A$ est de rang 2. Pour tout vecteur $U\ne 0$, on a alors

$$ {}^t U\,{}^t A A U=\|AU\|_2^2>0.$$

La matrice $\!{}^t A A$ est donc inversible. La formule du sujet donne les coordonnées estimées de l'épicentre

$$\boxed{\widehat X=A^+R=({}^t A A)^{-1}\,{}^t A R}.$$

Lorsque les mesures sont incompatibles, on minimise la **norme du résidu**. En effet, $\!{}^t A(A\widehat X-R)=0$, donc $A\widehat X-R$ est orthogonal aux colonnes de $A$. Pour tout $X$, le théorème de Pythagore donne

$$\|AX-R\|_2^2=\|A\widehat X-R\|_2^2+\|A(X-\widehat X)\|_2^2.$$

Le minimum est atteint uniquement pour $X=\widehat X$, puisque $A$ est de rang 2.

## Partie III — Propagation d'un tsunami

### Q25
#### Solution
En haute mer, quelques décimètres d'amplitude pour une longueur d'onde $\lambda_T\simeq 100\ \mathrm{km}$ donnent une pente caractéristique très faible, de l'ordre de $\zeta_{\max}/\lambda_T\sim 10^{-6}$ à $10^{-5}$. Le niveau varie en outre très lentement, sur une période d'environ 30 min. **Une telle déformation est difficile à détecter visuellement** depuis un navire.

### Q26
#### Solution
La propagation est unidimensionnelle selon $(Ox)$ : par invariance par translation selon $Oy$ et par symétrie du plan vertical $(xOz)$, la composante $v_y$ est nulle et les composantes ne dépendent que de $(x,z,t)$.

$$\boxed{\vec{v} = v_x(x, z, t)\,\vec{u_x} + v_z(x, z, t)\,\vec{u_z}}$$

### Q27
#### Solution
Sur la figure 11c, les ellipses sont très aplaties. La vitesse verticale est donc négligeable devant la vitesse horizontale. L'incompressibilité donne $\partial_x v_x+\partial_z v_z=0$. Comme les variations se font sur les échelles $\lambda$ horizontalement et $h$ verticalement, le rapport des amplitudes des vitesses est de l'ordre de $h/\lambda\ll 1$.

De plus, les ellipses ont pratiquement la même largeur à toutes les profondeurs. Pour l'onde sinusoïdale, à même période et à même abscisse, cela conduit à modéliser le mouvement horizontal comme uniforme sur la hauteur d'eau. On retient donc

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
En intégrant $\partial P/\partial z = -\rho g$ à $x$ et $t$ fixés : $P(x, z, t) = -\rho g z + f(x, t)$.

La continuité de la pression à l'interface air-eau, à la cote $z = h + \zeta(x, t)$, où règne la pression atmosphérique $P_0$, donne $f(x, t) = P_0 + \rho g\,(h + \zeta(x, t))$. Finalement :

$$\boxed{P(x, z, t) = P_0 + \rho g\,\big(h + \zeta(x, t) - z\big)}$$

### Q30
#### Solution
Bilan de masse, entre $t$ et $t + dt$, pour la tranche de fluide comprise entre $x$ et $x + dx$, de hauteur $h + \zeta(x, t)$ et de largeur $L_y$ (fluide incompressible) :

Le débit volumique par unité de largeur à l'abscisse $x$ est $q(x,t)=[h+\zeta(x,t)]v_x(x,t)$. La masse entrant algébriquement par les deux faces verticales s'écrit, au premier ordre en $dx$ et $dt$,

$$\begin{aligned}
\delta m_e &\simeq \rho L_y\,[q(x,t)-q(x+dx,t)]\,dt\\
&\simeq -\rho L_y\,\partial_x q\,dx\,dt.
\end{aligned}$$

Cette masse correspond à la variation du volume d'eau dans la tranche multipliée par $\rho$,

$$\delta m_e\simeq \rho L_y\,dx\,\partial_t\zeta\,dt.$$

En identifiant, on obtient $\partial_t\zeta=-\partial_x[(h+\zeta)v_x]$. À profondeur $h$ constante, pour $|\zeta|\ll h$ et une faible vitesse, le produit $\zeta v_x$ est du second ordre en perturbations. On le néglige, d'où

$$\boxed{\frac{\partial \zeta}{\partial t} \simeq -h\, \frac{\partial v_x}{\partial x}}$$

### Q31
#### Solution
En dérivant par rapport à $t$ l'équation de Q30 et en utilisant la projection selon $x$ de Q28, avec $\dfrac{\partial P}{\partial x} = \rho g\, \dfrac{\partial \zeta}{\partial x}$ (Q29) donc $\dfrac{\partial v_x}{\partial t} = -g\, \dfrac{\partial \zeta}{\partial x}$ :

$$\frac{\partial^2 \zeta}{\partial t^2} = -h\, \frac{\partial}{\partial x}\left(\frac{\partial v_x}{\partial t}\right) = g h\, \frac{\partial^2 \zeta}{\partial x^2}$$

$$\boxed{\frac{\partial^2 \zeta}{\partial t^2} - c^2\, \frac{\partial^2 \zeta}{\partial x^2} = 0}$$

La célérité est $c=\sqrt{gh}$.

C'est l'**équation de d'Alembert** (équation des ondes à une dimension).

### Q32
#### Solution
Lorsque $h$ ne varie pas, $c = \sqrt{g h}$ est une constante, indépendante de la pulsation (et de la longueur d'onde) : toutes les composantes de Fourier se propagent à la même vitesse de phase $c_p = c = \sqrt{g h}$.

$$\boxed{\text{Le milieu n'est pas dispersif lorsque } h \text{ est constante.}}$$

### Q33
#### Solution
- **Amplitude près des côtes.** La figure 13 montre que la profondeur diminue fortement au-delà de 4 000 km. Pour voir cette zone, il faut consulter la figure 12. L'amplitude y passe d'environ 0,25 m au large à plus de 10 m pour le dernier pic. La simulation rend bien compte de l'amplification.
- **Célérité.** Sur la figure 12, les positions successives sont séparées d'une heure. L'écart entre deux pics passe d'environ 800 km au large à moins de 100 km pour les deux derniers. La diminution de la vitesse est cohérente avec $c=\sqrt{gh}$.
- **Non-dispersion.** La figure 14 se limite aux 2 000 premiers kilomètres, où $h\simeq 5\ \mathrm{km}$. Les trois pics ont même hauteur et même largeur. Ils se déplacent d'environ 660 km en 3 000 s, soit à $220\ \mathrm{m\cdot s^{-1}}$, en accord avec $\sqrt{gh}$. Cette translation sans étalement est compatible avec Q32.

### Q34
#### Solution
Localement, l'onde se propage à la célérité $c(x) = \sqrt{g\, h(x)}$, donc le temps élémentaire est $dt = \dfrac{dx}{c(x)} = \dfrac{dx}{\sqrt{g\, h(x)}}$. En intégrant de l'épicentre ($x = 0$) au point d'abscisse $d$ :

$$\boxed{\tau_p = \int_0^d \frac{dx}{\sqrt{g\, h(x)}}}$$

### Q35
#### Solution
Méthode des rectangles (à gauche : la célérité est évaluée en chaque point $M_i$) :

```python
def Tpropag(dist):
    g = 10.0                        # intensité de la pesanteur, en m/s^2
    tau = 0.0                       # temps de propagation, en secondes
    for i in range(len(dist)):
        dx = dist[i][0] * 1e3       # distance Mi Mi+1, convertie de km en m
        h = dist[i][1]              # profondeur de l'eau en Mi, en m
        tau += dx / (g * h) ** 0.5  # rectangle à gauche : c(xi) = sqrt(g*h(xi))
    return tau / 3600.0             # conversion du résultat en heures
```

### Q36
#### Solution
En exprimant les durées en heures, le critère est $\lvert 7{,}66-\tau_{\text{réel}}\rvert\leq 0{,}01\,\tau_{\text{réel}}$. Il équivaut à

$$\boxed{\frac{7{,}66}{1{,}01}\leq\tau_{\text{réel}}\leq\frac{7{,}66}{0{,}99}}.$$

Les bornes sont environ 7,584 h et 7,737 h. Sur la figure 15, on repère l'arrivée par le **début de la première montée franche**, vers 7,6 h. L'écart vaut alors $0{,}06\ \mathrm{h}$, soit environ $0{,}79\,\%$ du temps mesuré.

**Le résultat est acceptable à 1 % près avec cette lecture.** Le choix du repère compte à cette précision. Le premier maximum, vers 7,75 h, se situe déjà au-delà de l'intervalle.

### Q37
#### Solution
**Oui, si le délai disponible est suffisant.** Les sismomètres détectent le séisme et permettent de localiser son épicentre. Les bouées DART confirment la propagation du tsunami et permettent d'affiner la prévision d'arrivée sur les côtes.

Les 7,7 h de Q36 correspondent au trajet jusqu'à la bouée 51407. Pour une côte donnée, le préavis dépend de la durée du trajet jusqu'à cette côte et du temps déjà écoulé lors de la diffusion de l'alerte. Il peut atteindre plusieurs heures au loin et être très court près de l'épicentre.

## Bilan

- **Partie I (sismomètre)**. Le capteur vérifie $\vec{F}_{Lap}=-Bli\,\vec{u}_z$ et $e=Bl\,v_b$. Pour $R_S\gg 2\pi L f_{\max}\simeq 63\ \Omega$, la tension suit la vitesse et le coefficient de frottement électrique vaut $\lambda_e=(Bl)^2/R_S$.
  Le mouvement relatif vérifie $M\ddot d_z+(\lambda_e+\lambda_m)\dot d_z+k d_z=-M\ddot Z_s$. C'est un **passe-haut** du second ordre de pulsation propre $\omega_0=\sqrt{k/M}$ et d'amortissement $\xi=(\lambda_e+\lambda_m)/(2\sqrt{kM})$.
  Avec $\omega_0=0{,}1\ \mathrm{rad\cdot s^{-1}}$ et $\xi=\sqrt{2}/2$, la bande 0,1–100 Hz est couverte à $|H|\approx 1$. **L'exigence est vérifiée.**
- **Partie II (localisation)** : trilatération par différence terme à terme des équations de cercles → droites $d_{ij}$ → système $AX = R$ de rang 2 pour trois stations non alignées ; conditionnement $\kappa = \lVert A' \rVert \lVert (A')^{-1} \rVert \geq 1$, optimal à $\kappa = 1$ ; nombreuses stations → pseudo-inverse $A^+ = ({}^t\!A A)^{-1}\,{}^t\!A$, solution des moindres carrés $X = A^+ R$.
- **Partie III (tsunami)** : eau peu profonde ($h/\lambda \ll 1$) → $\vec{v} \simeq v_x(x,t)\vec{u_x}$, $P = P_0 + \rho g(h + \zeta - z)$, bilan de masse $\partial\zeta/\partial t = -h\,\partial v_x/\partial x$.
  On en déduit l'équation de d'Alembert $\partial^2\zeta/\partial t^2 = gh\,\partial^2\zeta/\partial x^2$ avec $c = \sqrt{gh}$, **non dispersif** si $h$ constante.
  Le temps de propagation $\tau_p = \int_0^d dx/\sqrt{g h(x)}$ s'estime par rectangles en Python. Le résultat de 7,66 h jusqu'à la bouée DART 51407 est compatible à 1 % près avec le début de la montée lu vers 7,6 h. La chaîne d'alerte peut prévenir les populations si le délai est suffisant.
