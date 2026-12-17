# CCINP TPC — Physique 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/513de5ba70f5d1d9fbb70b2b2424b5500cb88483#diff-ca8442c51ab1de0546e7a76ec46bcbbcf6a7799fc8026a761833ba5b26de7f11) |

## Présentation du sujet

Épreuve de Physique du concours CCINP, filière TPC, session 2017 (mercredi 3 mai, 8 h – 12 h, durée 4 h, calculatrices autorisées). Le sujet comporte **deux problèmes indépendants** à questions (Q1 à Q38) :

- **Problème 1 — De la guitare à la diode laser** : Partie I (Q1–Q10), corde de guitare vibrante modélisée (équation de d'Alembert, ondes stationnaires, fréquences propres), puis confrontée aux documents (spectre de Fourier, accordage, tensions des cordes) ; Partie II (Q11–Q16), particule quantique dans un puits rectangulaire infini, appliquée à la zone active d'une diode laser.
- **Problème 2 — Dualité onde-corpuscule et onde de matière** : Partie I (Q17–Q21), interférences d'atomes de néon froids par des fentes de Young (chute libre) ; Partie II (Q22–Q29), expérience de Davisson et Germer (champ électrostatique du canon à électrons, puis diffraction d'électrons accélérés sous 54 V par un cristal de nickel) ; Partie III (Q30–Q38), interférences de molécules de fullerène C60 sur un réseau de fentes (formule des réseaux, cohérence spectrale).

Notions mobilisées : mécanique du point et ondes mécaniques à une dimension, interférences à deux ondes, diffraction par une fente et par un réseau, mécanique quantique (puits infini, longueur d'onde de de Broglie), électrostatique (symétries, théorème de Gauss, condensateur plan), cohérence d'une source réelle.

**Lectures de figures** : plusieurs réponses reposent sur une lecture graphique des documents (spectre de la figure 2, échelle de la figure 3(a), franges de la figure 7, courbes des figures 11 et 12). Ces lectures sont faites à l'œil : les valeurs qui en découlent sont des ordres de grandeur, donnés avec deux chiffres significatifs au plus.

## Problème 1 — De la guitare à la diode laser

## Partie I — Ondes stationnaires le long d'une corde vibrante

### Q1
#### Solution
Sur l'instrument, la corde est tendue horizontalement ; au repos, on observe qu'elle reste rectiligne et horizontale, sans flèche apparente : la pesanteur ne la fait pas fléchir de façon mesurable. Si le poids n'était pas négligeable devant la tension, la corde prendrait une forme de chaînette, de flèche $f \sim \mu g L^2/(8T_0)$. Avec les données du document 2 ($\mu \sim 10^{-3}$ kg/m, $L = 0{,}63$ m, $T_0 \sim 10$ N), on trouve $f \sim 5\times10^{-5}$ m, soit environ 0,05 mm, négligeable devant $L$. L'observation de la corde horizontale au repos valide donc l'hypothèse (H1).

### Q2
#### Solution
La tension exercée par une portion de corde est dirigée suivant la tangente locale à la corde. Notons $\alpha(x,t)$ l'angle local de la corde avec l'horizontale ($\tan\alpha = \partial z/\partial x$), $T_g$ et $T_d$ les normes des deux tensions, $\vec{u}_x$ et $\vec{u}_z$ les vecteurs unitaires horizontal et vertical. De façon exacte :
$$\vec{T_g} = -T_g\left(\cos\alpha(x,t)\,\vec{u}_x + \sin\alpha(x,t)\,\vec{u}_z\right)$$
$$\vec{T_d} = T_d\left(\cos\alpha(x+dx,t)\,\vec{u}_x + \sin\alpha(x+dx,t)\,\vec{u}_z\right)$$
Le mouvement étant strictement vertical (H3), l'accélération horizontale du tronçon est nulle : la projection du principe fondamental de la dynamique sur $\vec{u}_x$ donne $T_d\cos\alpha(x+dx,t) = T_g\cos\alpha(x,t)$. La composante horizontale $T\cos\alpha$ est donc uniforme le long de la corde ; elle vaut $T_0$, sa valeur au repos (où $\alpha = 0$). Avec (H4), $\alpha$ est un infiniment petit du premier ordre : $\cos\alpha \simeq 1$ et $\sin\alpha \simeq \alpha$ à l'ordre 1, d'où
$$\vec{T_g} \simeq -T_0\left(\vec{u}_x + \alpha(x,t)\,\vec{u}_z\right)$$
$$\vec{T_d} \simeq T_0\left(\vec{u}_x + \alpha(x+dx,t)\,\vec{u}_z\right)$$
et, la norme valant $T_0/\cos\alpha \simeq T_0$ à cet ordre :
$$\boxed{\|\vec{T_g}\| = \|\vec{T_d}\| = T_0}$$

### Q3
#### Solution
Principe fondamental de la dynamique appliqué au tronçon $[x, x+dx]$, de masse $dm = \mu\,dx$, dans le référentiel galiléen. Bilan des forces : $\vec{T_g}$ et $\vec{T_d}$ (le poids est négligé, H1 ; pas de dissipation, H2). Projection sur $\vec{u}_z$ (le mouvement est vertical, H3) :
$$\mu\,dx\,\frac{\partial^2 z}{\partial t^2} = T_0\,\alpha(x+dx,t) - T_0\,\alpha(x,t)$$
(composantes verticales de Q2, linéarisées avec H4). À l'ordre 1 en $dx$, $\alpha(x+dx,t) - \alpha(x,t) = \frac{\partial\alpha}{\partial x}\,dx$, d'où
$$\boxed{\mu\,\frac{\partial^2 z}{\partial t^2} = T_0\,\frac{\partial\alpha(x,t)}{\partial x}}$$
Hypothèses employées : (H1) pour négliger le poids, (H2) pour n'avoir que les deux tensions dans le bilan, (H3) pour une accélération purement verticale (d'où $T\cos\alpha = T_0$ et la projection sur $\vec{u}_z$), (H4) pour linéariser $\sin\alpha$ et $\cos\alpha$.

### Q4
#### Solution
Avec (H4), $\alpha \simeq \tan\alpha = \frac{\partial z}{\partial x}$, donc $\frac{\partial\alpha}{\partial x} = \frac{\partial^2 z}{\partial x^2}$ : l'équation de Q3 se met sous la forme
$$\frac{\partial^2 z}{\partial t^2} = c^2\,\frac{\partial^2 z}{\partial x^2}$$
avec
$$\boxed{c = \sqrt{\frac{T_0}{\mu}}}$$
C'est l'**équation de d'Alembert** (équation des ondes à une dimension). $c$ est la **célérité des ondes transversales** : la vitesse à laquelle une déformation se propage le long de la corde. Unité SI : $\sqrt{\mathrm{N}/(\mathrm{kg\cdot m^{-1}})} = \sqrt{\mathrm{kg\cdot m\cdot s^{-2}\cdot m\cdot kg^{-1}}} = \mathrm{m\cdot s^{-1}}$.

### Q5
#### Solution
La forme $z(x,t) = Z_n\sin\left(\frac{\omega_n x}{c}\right)\cos(\omega_n t)$, où les variables $x$ et $t$ sont séparées, est une **onde stationnaire** (mode propre de vibration) : tous les points de la corde vibrent en phase ou en opposition de phase, avec une amplitude $Z_n\left|\sin(\omega_n x/c)\right|$ qui ne dépend que de $x$ (nœuds et ventres fixes).

### Q6
#### Solution
Conditions aux limites : la corde est fixée en ses deux extrémités, donc
$$z(0,t) = 0 \quad\text{et}\quad z(L,t) = 0$$
La forme proposée satisfait $z(0,t) = 0$ à tout instant. En $x = L$, il faut $Z_n\sin(\omega_n L/c)\cos(\omega_n t) = 0$ à tout instant, avec $Z_n \neq 0$ : donc $\sin(\omega_n L/c) = 0$, soit $\omega_n L/c = n\pi$ avec $n$ entier, strictement positif pour une pulsation positive et non nulle. D'où la quantification :
$$\boxed{\omega_n = n\,\frac{\pi c}{L}, \qquad n \in \mathbb{N}^*}$$

### Q7
#### Solution
La fréquence du mode $n$ vaut $f_n = \omega_n/(2\pi) = \frac{n}{2L}\sqrt{\frac{T_0}{\mu}}$. Pour le fondamental ($n = 1$) :
$$f_1 = \frac{1}{2L}\sqrt{\frac{T_0}{\mu}}$$
- (I1) : $f_1 \propto 1/\sqrt{\mu}$ — plus la corde est légère (μ faible), plus la fréquence est élevée (cordes aiguës plus fines) ;
- (I2) : $f_1 \propto \sqrt{T_0}$ — plus la corde est tendue, plus la fréquence est élevée ;
- (I3) : $f_1 \propto 1/L$ — plus la corde est longue, plus la fréquence est basse.
Les trois affirmations du document 1 sont justifiées.

### Q8
#### Solution
Lecture du spectre (figure 2) : les pics sont régulièrement espacés d'environ 250 Hz (≈ 250, 500, 750, …, 2 500 Hz) ; ce sont les harmoniques $f_n = n f_1$ d'un fondamental $f_1 \approx 250$ Hz. Les modes impairs sont à ≈ 250 Hz ($n = 1$), 750 Hz ($n = 3$), 1 250 Hz ($n = 5$), 1 750 Hz ($n = 7$) et 2 250 Hz ($n = 9$). Les trois plus grands sont $n = 3$ (presque aussi haut que le pic maximal, à 1 000 Hz), puis $n = 1$ et $n = 7$, de hauteurs voisines (environ un tiers de celle de $n = 3$) ; les pics $n = 5$ et $n = 9$ sont beaucoup plus petits. À un instant où $\cos(\omega_n t) = 1$, l'allure de la corde dans le mode $n$ est :
$$z_n(x) = Z_n\sin\left(\frac{n\pi x}{L}\right)$$

| Mode | Fréquence | Allure entre $x = 0$ et $x = L$ | Amplitude relative lue |
|---|---|---|---|
| $n = 1$ | ≈ 250 Hz | 1 fuseau, ventre en $L/2$ | ≈ 0,35 |
| $n = 3$ | ≈ 750 Hz | 3 fuseaux, nœuds en $L/3$ et $2L/3$ | 1 (référence) |
| $n = 7$ | ≈ 1 750 Hz | 7 fuseaux, nœuds en $kL/7$ ($k = 1$ à $6$) | ≈ 0,35 |

Sur le dessin, on trace trois sinusoïdes nulles en $x = 0$ et $x = L$, deux fuseaux voisins étant de signes opposés, celle du mode 3 environ trois fois plus haute que les deux autres. (Hauteurs lues à l'œil sur la figure 2 : seul le classement compte.)

### Q9
#### Solution
Démarche : dans le spectre de la figure 2, le pic de plus basse fréquence est le fondamental $f_1$ de la corde et les autres pics sont ses harmoniques $n f_1$ (Q6). Le premier pic est à environ 250 Hz ; pour gagner en précision, on lit le dixième pic, juste en dessous de 2 500 Hz, ce qui donne $f_1$ légèrement inférieure à 250 Hz. On compare au tableau d'accordage du document 1 (82,40 ; 110,0 ; 146,8 ; 196,0 ; 246,9 ; 329,6 Hz) : seule la corde 5 convient, les fréquences voisines (196,0 Hz et 329,6 Hz) étant exclues sans ambiguïté.
$$\boxed{\text{corde excitée : corde 5 (Si}_2\text{), } f_1 = 246{,}9\ \mathrm{Hz}}$$

### Q10
#### Solution
Pour chaque corde, la fréquence fondamentale et la masse linéique sont reliées par $f_1 = \frac{1}{2L}\sqrt{T_0/\mu}$, donc
$$T_0 = 4\mu L^2 f_1^2 = \pi\,\rho\,L^2\,d^2 f_1^2$$
avec $\rho = 1140$ kg/m³, $L = 0{,}63$ m, et le couple $(d, f_1)$ de chaque corde (documents 1 et 2) :

| Corde | $d$ (mm) | $f_1$ (Hz) | $T_0$ (N) | $T_0/g$ (kgf) |
|---|---|---|---|---|
| 1 | 1,07 | 82,40 | 11,0 | 1,1 |
| 2 | 0,81 | 110,0 | 11,3 | 1,2 |
| 3 | 0,61 | 146,8 | 11,4 | 1,2 |
| 4 | 0,41 | 196,0 | 9,2 | 0,94 |
| 5 | 0,25 | 246,9 | 5,4 | 0,55 |
| 6 | 0,23 | 329,6 | 8,2 | 0,83 |

Par corde, les données donnent $T_0 \approx 5$ à $11$ N, soit environ **0,6 à 1,2 kgf** : l'affirmation « 5 à 15 kg par corde » n'est **pas validée** prise à la lettre (ordre de grandeur dix fois trop faible). En revanche, la traction **totale** des six cordes vaut $\sum T_0 \approx 56{,}5$ N $\approx 5{,}8$ kgf, qui tombe bien dans la plage 5–15 kg : l'affirmation n'est cohérente avec les données que si elle désigne la traction totale exercée sur le manche, pas chaque corde individuellement.

## Partie II — Particule quantique dans un puits rectangulaire infini

### Q11
#### Solution
Dans la zone $0 \le x \le L$, le potentiel est nul : l'équation de Schrödinger des états stationnaires s'écrit
$$\frac{d^2\varphi}{dx^2} + \frac{2m}{\hbar^2}\,E\,\varphi = 0$$
En posant $k = \sqrt{2mE/\hbar^2}$ (avec $E > 0$) :
$$\frac{d^2\varphi}{dx^2} + k^2\varphi = 0$$
Forme générale de la fonction d'onde spatiale :
$$\varphi(x) = A\sin(kx) + B\cos(kx)$$
(ou, de façon équivalente, $\varphi(x) = C e^{ikx} + D e^{-ikx}$).

### Q12
#### Solution
À l'extérieur du puits, $V = +\infty$ : la particule ne peut pas s'y trouver, donc $\varphi = 0$ pour $x < 0$ et $x > L$. La fonction d'onde étant continue, on en déduit
$$\varphi(x=0) = \varphi(x=L) = 0$$
Par ailleurs, $|\varphi(x)|^2$ est une densité de probabilité de présence : la probabilité totale de trouver la particule dans le puits vaut 1, d'où la condition de normalisation :
$$\int_0^L |\varphi(x)|^2\,dx = 1$$

### Q13
#### Solution
La condition $\varphi(0) = 0$ impose $B = 0$. La condition $\varphi(L) = 0$ impose $A\sin(kL) = 0$ : comme $A \neq 0$ (sinon $\varphi \equiv 0$), il vient $kL = n\pi$ avec $n$ entier non nul, soit $k = n\pi/L$. Ainsi :
$$\varphi(x) = A\sin\left(\frac{n\pi x}{L}\right)$$
La normalisation donne $A^2\int_0^L \sin^2(n\pi x/L)\,dx = A^2\,L/2 = 1$, soit $A = \sqrt{2/L}$. Avec $k = \sqrt{2mE}/\hbar$, on obtient bien, pour $0 \le x \le L$ :
$$\boxed{\varphi(x) = \sqrt{\frac{2}{L}}\,\sin\left(\sqrt{\frac{2mE}{\hbar^2}}\;x\right)}$$

### Q14
#### Solution
La condition $kL = n\pi$ ne retient que certaines valeurs de $k$, donc certaines fonctions d'onde : la fonction d'onde est **quantifiée** ($n$ entier strictement positif). Lien avec la corde vibrante : c'est la même structure mathématique — même équation différentielle pour la partie spatiale ($f'' + k^2 f = 0$) dans la zone où $V = 0$, mêmes conditions aux limites (extrémités fixées pour la corde, $\varphi$ nulle aux bords pour le puits) — d'où la même quantification $k_n = n\pi/L$. La longueur d'onde de de Broglie de la particule s'ajuste à la largeur du puits : $L = n\lambda/2$ (n demi-longueurs d'onde dans le puits), comme pour la corde.

### Q15
#### Solution
L'énergie se déduit de $k^2 = 2mE/\hbar^2$ et de la quantification $k_n = n\pi/L$ :
$$E_n = \frac{\hbar^2 k_n^2}{2m} = \frac{\hbar^2}{2m}\left(\frac{n\pi}{L}\right)^2$$
$$\boxed{E_n = n^2\,\frac{\pi^2\hbar^2}{2mL^2}, \qquad n \in \mathbb{N}^*}$$

### Q16
#### Solution
Largeur du puits : sur la figure 3(a), la couche active (bande sombre, entre les repères $0$ et $L$) occupe un peu moins de 40 % de la flèche d'échelle de 5,0 nm :
$$\boxed{L \approx 1{,}9\ \mathrm{nm}}$$
(lecture à 0,1 nm près). Niveau le plus bas du puits infini pour un électron ($m = m_e$, $n = 1$) :
$$E_1 = \frac{\pi^2\hbar^2}{2m_e L^2} = \frac{\pi^2\times(1{,}1\times10^{-34})^2}{2\times9{,}1\times10^{-31}\times(1{,}9\times10^{-9})^2}$$
$$\boxed{E_1 \approx 1{,}8\times10^{-20}\ \mathrm{J} \approx 0{,}11\ \mathrm{eV}}$$
Comparaison : la figure 3(b) indique $E_1 = 68$ meV, $E_2 = 263$ meV, $E_3 = 585$ meV et $E_4 = 949$ meV. Le modèle donne le bon ordre de grandeur mais surestime $E_1$ (≈ 110 meV, soit un facteur ≈ 1,7), et la loi $E_n = n^2E_1$ n'est qu'approchée : les rapports $E_n/E_1$ de la figure valent 3,9 ; 8,6 ; 14,0 au lieu de 4 ; 9 ; 16, l'écart augmentant avec $n$. Le modèle est mis en défaut parce que le puits réel n'est **pas de profondeur infinie** : les couches barrières ont une hauteur finie, la fonction d'onde ne s'annule pas aux bords et pénètre dans les barrières (onde évanescente). La particule est moins confinée que dans le puits infini de même largeur : ses niveaux sont plus bas, d'autant plus que le niveau est proche du haut de la barrière. S'y ajoute le fait que, dans le semi-conducteur, le porteur de charge n'a pas la masse $m_e$ de l'électron libre.

## Problème 2 — Dualité onde-corpuscule et onde de matière

## Partie I — Interférences d'atomes de néon froid

### Q17
#### Solution
- Caractère **corpusculaire** : chaque atome de néon est détecté individuellement sur l'écran MPC sous la forme d'un **impact localisé** (environ 6 000 impacts sur la figure du document 5) ; l'atome arrive en un seul « morceau », il ne se scinde pas.
- Caractère **ondulatoire** : la répartition statistique de l'ensemble des impacts dessine des **franges d'interférences** (alternance de maxima et de minima), comme pour des ondes. La position d'un impact individuel n'est pas prévisible : seule une probabilité de présence (fonction d'onde) l'est.

### Q18
#### Solution
a) Masse d'un atome de néon :
$$m^* = \frac{M(\mathrm{Ne})}{N_A} = \frac{20\times10^{-3}}{6{,}02\times10^{23}}$$
$$\boxed{m^* \approx 3{,}3\times10^{-26}\ \mathrm{kg}}$$

b) Les atomes quittent le piège sans vitesse initiale et tombent en chute libre depuis la hauteur $\ell = 76$ mm ; la conservation de l'énergie mécanique donne $\frac{1}{2}m^* v_f^2 = m^* g\ell$ :
$$v_f = \sqrt{2g\ell} = \sqrt{2\times9{,}8\times0{,}076}$$
$$\boxed{v_f \approx 1{,}2\ \mathrm{m\cdot s^{-1}}}\quad (1{,}22\ \mathrm{m/s})$$

c) Longueur d'onde de de Broglie au niveau des fentes :
$$\lambda = \frac{h}{m^* v_f} = \frac{6{,}63\times10^{-34}}{3{,}32\times10^{-26}\times1{,}22}$$
$$\boxed{\lambda \approx 1{,}6\times10^{-8}\ \mathrm{m} \approx 16\ \mathrm{nm}}$$
Les atomes doivent être traités comme des objets quantiques parce qu'ils présentent des interférences (document 5) : seules des ondes de matière expliquent les franges observées. L'interfrange attendue ($\sim 0{,}3$ mm, Q20.c) est grande devant la résolution du détecteur (20 μm), donc le comportement ondulatoire est mesurable bien que $\lambda$ soit petite en valeur absolue.

d) Il est plus difficile de réaliser l'expérience avec des atomes qu'avec des électrons parce que les électrons, chargés, s'accélèrent et se focalisent facilement par des champs électromagnétiques (optique électronique) et on règle leur $\lambda$ par la tension accélératrice, tandis que les atomes sont **neutres** et beaucoup plus lourds ($m^* \approx 3{,}6\times10^4\,m_e$) : à énergie égale, leur vitesse — donc leur $\lambda$ — est bien plus faible. C'est pourquoi on utilise des atomes **froids** (2,5 mK) : à température ambiante ($v \sim 600$ m/s), on aurait $\lambda = h/(m^*v) \approx 3\times10^{-11}$ m, d'où une interfrange $\lambda D/a \approx 0{,}6\ \mu$m, inférieure à la résolution du MPC (20 μm) : aucune frange ne serait visible.

### Q19
#### Solution
Diffraction par une fente de largeur $b = 2{,}0\ \mu$m : la tache centrale de diffraction s'étend angulairement entre $-\lambda/b$ et $+\lambda/b$. Sur l'écran situé à la distance $D = 113$ mm, sa largeur vaut
$$\delta x \approx \frac{2\lambda D}{b} = \frac{2\times1{,}63\times10^{-8}\times0{,}113}{2{,}0\times10^{-6}}$$
$$\boxed{\delta x \approx 1{,}8\times10^{-3}\ \mathrm{m} \approx 1{,}8\ \mathrm{mm}}$$
C'est très supérieur à la résolution du MPC (20 μm) : la tache de diffraction d'un atome est parfaitement résolue par le détecteur.

### Q20
#### Solution
a) Les fentes S1 et S2 sont séparées de $a$ ; M a pour abscisse $x$ sur l'écran situé à la distance $D$ ($D \gg a, x$). Par Pythagore :
$$S_1M = \sqrt{D^2 + \left(\frac{a-2x}{2}\right)^2}$$
En posant $u = (a-2x)/(2D) \ll 1$ et en utilisant $(1+u^2)^{1/2} \simeq 1 + u^2/2$ (formulaire) :
$$S_1M \simeq D + \frac{(a-2x)^2}{8D}$$
$$S_2M \simeq D + \frac{(a+2x)^2}{8D}$$
(à l'ordre le plus bas non nul en $(2x\pm a)/(2D)$).

b) Différence de marche :
$$\delta = S_2M - S_1M = \frac{(a+2x)^2 - (a-2x)^2}{8D} = \frac{8ax}{8D}$$
$$\delta = \frac{a\,x}{D}$$
Déphasage entre les deux ondes au point M :
$$\boxed{\Delta\varphi = \frac{2\pi}{\lambda}\,\delta = \frac{2\pi a x}{\lambda D}}$$

c) Interférences constructives quand $\Delta\varphi = 2k\pi$, soit $x_k = k\,\lambda D/a$. L'interfrange théorique est :
$$i_{th} = x_{k+1} - x_k$$
$$\boxed{i_{th} = \frac{\lambda D}{a} = \frac{1{,}63\times10^{-8}\times0{,}113}{6{,}0\times10^{-6}} \approx 3{,}1\times10^{-4}\ \mathrm{m} \approx 0{,}31\ \mathrm{mm}}$$

d) Sur la figure 7 (document 5), les franges sont les bandes verticales où s'accumulent les impacts. On en compte quatre à cinq sur une largeur voisine de celle de la barre d'échelle (1 mm) :
$$\boxed{i_{exp} \approx 0{,}2\ \text{à}\ 0{,}25\ \mathrm{mm}}$$
(lecture grossière, les franges étant peu nettes). Commentaire : l'ordre de grandeur est celui de $i_{th}$, et l'interfrange est très supérieur à la résolution du MPC (20 μm), ce qui rend les franges observables. Mais la valeur mesurée est nettement plus faible que $i_{th} \approx 0{,}31$ mm : le modèle à longueur d'onde constante surestime l'interfrange (Q21).

### Q21
#### Solution
a) $\alpha = \frac{2gD}{v_f^2}$ ; analyse dimensionnelle : $\frac{(\mathrm{m\cdot s^{-2}})\cdot\mathrm{m}}{(\mathrm{m\cdot s^{-1}})^2} = 1$. Le coefficient $\alpha$ est **sans dimension** ; il compare l'énergie potentielle de pesanteur sur la distance $D$, $m g D$, à l'énergie cinétique à l'arrivée aux fentes $\frac{1}{2}m v_f^2$ :
$$\alpha = \frac{mgD}{\frac{1}{2}m v_f^2}$$
(Numériquement, comme $v_f^2 = 2g\ell$, on a $\alpha = D/\ell = 113/76 \approx 1{,}5$.)

b) L'énoncé donne $i_{th}' = \frac{h}{m^* v_f}\,\frac{D}{a}\times\frac{2\left(\sqrt{1+\alpha}-1\right)}{\alpha}$, c'est-à-dire $i_{th}$ multiplié par un facteur correctif. Avec $\alpha = D/\ell \approx 1{,}49$ :
$$\frac{2\left(\sqrt{1+\alpha}-1\right)}{\alpha} = \frac{2\times(1{,}577-1)}{1{,}487} \approx 0{,}776$$
$$i_{th}' = 0{,}776\times i_{th} = 0{,}776\times3{,}08\times10^{-4}$$
$$\boxed{i_{th}' \approx 2{,}4\times10^{-4}\ \mathrm{m} \approx 0{,}24\ \mathrm{mm}}$$
Cette valeur, inférieure de 22 % à $i_{th} \approx 0{,}31$ mm, est en accord avec la lecture de la figure 7 ($i_{exp} \approx 0{,}2$ à $0{,}25$ mm).

c) Si $\alpha \ll 1$, le formulaire donne $\sqrt{1+\alpha} \simeq 1 + \alpha/2$, donc $2\left(\sqrt{1+\alpha}-1\right)/\alpha \simeq 1$ et
$$i_{th}' \simeq \frac{h}{m^* v_f}\,\frac{D}{a} = \frac{\lambda D}{a} = i_{th}$$
On retrouve bien l'expression de Q20.c. Commentaire : $\alpha \ll 1$ signifie $gD \ll v_f^2/2$, c'est-à-dire $D \ll \ell$ : la vitesse des atomes ne varie presque pas entre les fentes et l'écran, et leur longueur d'onde reste constante (hypothèse de Q20.b). Ici $\alpha \approx 1{,}5$ n'est pas petit : l'approximation n'est pas justifiée. Les atomes continuent d'accélérer après les fentes, leur longueur d'onde de de Broglie diminue pendant la chute (ils atteignent l'écran en moins de temps que $D/v_f$) et les franges sont plus serrées : c'est la raison de la correction.

## Partie II — Expérience de Davisson et Germer

### Q22
#### Solution
Le plan chargé est le plan $(xOy)$, de densité surfacique uniforme $\sigma$. Symétries : tout plan contenant $M$ et perpendiculaire au plan chargé est un plan de symétrie de la distribution de charges. Le champ $\vec{E}(M)$ appartient à chacun de ces plans, donc à leur intersection, la droite passant par $M$ et parallèle à $(Oz)$ : il est dirigé selon $\vec{u}_z$, perpendiculairement au plan chargé. Invariances : la distribution est invariante par toute translation parallèle au plan (selon $x$ ou $y$), donc le champ ne dépend ni de $x$ ni de $y$ :
$$\boxed{\vec{E}(M) = E_z(z)\,\vec{u}_z}$$

### Q23
#### Solution
Le plan chargé $(xOy)$ est lui-même un plan de symétrie de la distribution. Le champ en $M'$, symétrique de $M$ par rapport à ce plan, est le symétrique du champ en $M$ : sa composante normale au plan change de signe. La fonction $E_z$ est donc impaire :
$$\boxed{E_z(-z) = -E_z(z)}$$

### Q24
#### Solution
Théorème de Gauss appliqué à un cylindre fermé d'axe parallèle à $(Oz)$, de section $S$, dont les bases sont aux cotes $z > 0$ et $-z$. Le champ étant parallèle à $\vec{u}_z$, son flux à travers la surface latérale est nul. Le flux sortant vaut $E_z(z)\,S$ à travers la base supérieure (normale $+\vec{u}_z$) et $-E_z(-z)\,S = E_z(z)\,S$ à travers la base inférieure (normale $-\vec{u}_z$, puis Q23). La charge intérieure est $\sigma S$ :
$$2E_z(z)\,S = \frac{\sigma S}{\varepsilon_0}$$
soit $E_z(z) = \frac{\sigma}{2\varepsilon_0}$ pour $z > 0$, et l'opposé pour $z < 0$ par imparité :
$$\boxed{\vec{E} = \frac{\sigma}{2\varepsilon_0}\,\vec{u}_z\ \text{si}\ z > 0, \qquad \vec{E} = -\frac{\sigma}{2\varepsilon_0}\,\vec{u}_z\ \text{si}\ z < 0}$$
Le champ est uniforme de chaque côté du plan et s'en éloigne si $\sigma > 0$.

### Q25
#### Solution
Par superposition, le champ total est la somme des champs créés par chaque plan, donnés par Q24 en remplaçant $z$ par la cote comptée à partir du plan considéré, et $\sigma$ par $-\sigma$ pour le plan négatif :

| Zone | Plan $+\sigma$ (cote $d/2$) | Plan $-\sigma$ (cote $-d/2$) | Champ total |
|---|---|---|---|
| $z > d/2$ | $+\frac{\sigma}{2\varepsilon_0}\vec{u}_z$ | $-\frac{\sigma}{2\varepsilon_0}\vec{u}_z$ | $\vec{0}$ |
| $-d/2 < z < d/2$ | $-\frac{\sigma}{2\varepsilon_0}\vec{u}_z$ | $-\frac{\sigma}{2\varepsilon_0}\vec{u}_z$ | $-\frac{\sigma}{\varepsilon_0}\vec{u}_z$ |
| $z < -d/2$ | $-\frac{\sigma}{2\varepsilon_0}\vec{u}_z$ | $+\frac{\sigma}{2\varepsilon_0}\vec{u}_z$ | $\vec{0}$ |

$$\boxed{\vec{E} = -\frac{\sigma}{\varepsilon_0}\,\vec{u}_z\ \text{entre les armatures}, \qquad \vec{E} = \vec{0}\ \text{à l'extérieur}}$$
Entre les armatures, le champ est uniforme et dirigé de l'armature positive vers l'armature négative, comme sur le schéma de l'énoncé.

### Q26
#### Solution
La particule de charge $q$ subit la force $\vec{F} = q\vec{E}$, et le champ électrostatique dérive du potentiel : $\vec{E} = -\overrightarrow{\mathrm{grad}}\,V$, soit ici $\vec{E} = -\frac{dV}{dz}\,\vec{u}_z$. Le travail élémentaire de cette force pour un déplacement élémentaire, de composante $dz$ selon $\vec{u}_z$, vaut
$$\delta W = qE_z\,dz = -q\,\frac{dV}{dz}\,dz = -d(qV)$$
Ce travail est l'opposé de la différentielle d'une fonction de la position : la force est conservative et dérive de l'énergie potentielle $\mathcal{E}_p$ telle que $\delta W = -d\mathcal{E}_p$, définie à une constante additive près :
$$\boxed{\mathcal{E}_p = qV(z) + K}$$

### Q27
#### Solution
Bilan énergétique pour l'électron parti du repos de l'armature de potentiel $V_1$ et accéléré jusqu'à $V_2$ ($U = V_2 - V_1 = 54$ V) : le travail de la force électrique fournit l'énergie cinétique, $eU = \frac{1}{2}m_e v_0^2$ :
$$v_0 = \sqrt{\frac{2eU}{m_e}} = \sqrt{\frac{2\times1{,}6\times10^{-19}\times54}{9{,}1\times10^{-31}}}$$
$$\boxed{v_0 \approx 4{,}4\times10^{6}\ \mathrm{m\cdot s^{-1}}}\quad (4{,}36\times10^6\ \mathrm{m/s})$$
Faut-il un cadre relativiste ? Non : $v_0/c \approx 0{,}015 \ll 1$ et $eU = 54$ eV $\ll m_e c^2 \approx 511$ keV, la mécanique classique suffit.

### Q28
#### Solution
$$\lambda = \frac{h}{m_e v_0} = \frac{6{,}63\times10^{-34}}{9{,}1\times10^{-31}\times4{,}36\times10^{6}}$$
$$\boxed{\lambda \approx 1{,}7\times10^{-10}\ \mathrm{m} \approx 0{,}17\ \mathrm{nm}}$$
Par analogie avec les conclusions de Max von Laue (document 7) : $\lambda$ est du même ordre de grandeur (0,1 nm) que les distances interatomiques d'un cristal ; comme les rayons X, les électrons sont donc diffractés par le cristal de nickel — c'est la manifestation ondulatoire de la matière.

### Q29
#### Solution
Sur la figure 8 (document 6), le maximum d'intensité diffractée est repéré par $\theta_{max} = 50°$. La rangée d'atomes de la surface, de pas $a$, éclairée en incidence normale, diffracte selon la relation du document 7, $a\sin\theta_k = k\lambda$. Le pic représenté étant le seul d'ordre non nul, c'est l'ordre $k = 1$ :
$$a = \frac{\lambda}{\sin\theta_{max}} = \frac{1{,}67\times10^{-10}}{\sin 50°}$$
$$\boxed{a \approx 2{,}2\times10^{-10}\ \mathrm{m} \approx 0{,}22\ \mathrm{nm}}$$
Commentaire : c'est l'ordre de grandeur des distances interatomiques dans un cristal (0,1 nm, document 7). La valeur est cohérente avec l'unicité du pic : l'ordre 2 exigerait $\sin\theta_2 = 2\lambda/a \approx 1{,}5 > 1$, il n'existe pas. Le cristal se comporte comme un réseau pour l'onde de matière, et l'expérience valide quantitativement la relation de de Broglie.

## Partie III — Interférences de molécules de fullerène

### Q30
#### Solution
Sur la figure 13, $H$ est le projeté de $T_{m+1}$ sur le rayon incident qui arrive en $T_m$, et $K$ le projeté de $T_m$ sur le rayon émergeant de $T_{m+1}$. La source et le point $M$ étant à l'infini, $T_{m+1}H$ et $T_mK$ sont des surfaces d'onde (théorème de Malus) : $(ST_{m+1}) = (SH)$ et $(T_mM) = (KM)$. Dans un milieu d'indice 1, le rayon passant par $T_m$ parcourt donc en plus $HT_m = a\sin\theta_0$ avant le réseau, et celui passant par $T_{m+1}$ parcourt en plus $T_{m+1}K = a\sin\theta$ après le réseau :
$$\delta = (ST_{m+1}M) - (ST_mM) = T_{m+1}K - HT_m$$
$$\boxed{\delta = a(\sin\theta - \sin\theta_0)}$$
Les interférences sont constructives quand les ondes issues de deux fentes consécutives sont en phase, soit $\delta = k\lambda$ avec $k$ entier relatif, d'où la formule fondamentale des réseaux :
$$\boxed{\sin\theta_k - \sin\theta_0 = k\,\frac{\lambda}{a}}$$

### Q31
#### Solution
Quand le nombre de fentes $N$ augmente, les maxima principaux restent aux mêmes positions ($\varphi = 2k\pi$) mais deviennent de plus en plus **étroits** (largeur $\propto 1/N$) et, en valeur absolue, de plus en plus **intenses** ($I_{max} \propto N^2$ ; sur la figure, normalisée, leur hauteur reste égale à 1) ; les maxima secondaires, de plus en plus nombreux ($N-2$ entre deux maxima principaux), gardent une intensité relative très faible. Pour $N$ grand, le réseau ne diffracte plus que dans des directions très précises.

### Q32
#### Solution
En incidence normale ($\theta_0 = 0$), les maxima sont à $\sin\theta_k = k\lambda/a$. Pour $x \ll D$, $\sin\theta_k \simeq \tan\theta_k \simeq x_k/D$ :
$$x_k \simeq k\,\frac{\lambda D}{a}$$
La distance entre deux pics adjacents d'intensité maximale vaut donc :
$$\Delta x = x_{k+1} - x_k$$
$$\boxed{\Delta x = \frac{\lambda D}{a}}$$

### Q33
#### Solution
Masse d'une molécule de fullerène C60 ($M(\mathrm{C}_{60}) = 60\,M(\mathrm{C}) = 720$ g/mol) :
$$m = \frac{720\times10^{-3}}{6{,}02\times10^{23}}$$
$$\boxed{m \approx 1{,}2\times10^{-24}\ \mathrm{kg}}$$
Longueur d'onde moyenne de de Broglie : sur la figure 11 (document 8), la distribution des vitesses est maximale pour $v_m \approx 200$ m/s, d'où
$$\lambda_m = \frac{h}{m v_m} = \frac{6{,}63\times10^{-34}}{1{,}20\times10^{-24}\times200}$$
$$\boxed{\lambda_m \approx 2{,}8\times10^{-12}\ \mathrm{m} \approx 2{,}8\ \mathrm{pm}}$$

### Q34
#### Solution
Avec $a = 100$ nm et $D = 1{,}25$ m (document 8) :
$$\Delta x = \frac{\lambda_m D}{a} = \frac{2{,}8\times10^{-12}\times1{,}25}{1{,}00\times10^{-7}}$$
$$\boxed{\Delta x \approx 3{,}5\times10^{-5}\ \mathrm{m} \approx 35\ \mu\mathrm{m}}$$
Comparaison avec l'expérience : sur la figure 12, les deux pics latéraux qui encadrent le pic central sont à environ $\pm 30\ \mu$m. L'accord est correct (écart d'environ 15 %), compte tenu de l'incertitude sur $v_m$ : une vitesse de 230 m/s donnerait 30 μm.

### Q35
#### Solution
La largeur à mi-hauteur $\Delta v$ de la distribution de vitesses (figure 11) se traduit sur les longueurs d'onde par $\lambda = h/(mv)$ :
$$\Delta\lambda \approx \frac{h}{m v_m^2}\,\Delta v = \lambda_m\,\frac{\Delta v}{v_m}$$
Sur la figure 11, la courbe est à mi-hauteur pour $v_1 \approx 140$ m/s et $v_2 \approx 270$ m/s, soit $\Delta v \approx 130$ m/s :
$$\boxed{\Delta\lambda \approx 2{,}8\times\frac{130}{200} \approx 2\ \mathrm{pm}}$$
(le calcul direct $\frac{h}{mv_1} - \frac{h}{mv_2} \approx 4{,}0 - 2{,}1$ pm donne la même valeur). Conséquence d'un élargissement spectral : chaque longueur d'onde $\lambda$ produit son propre système de franges, d'interfrange $\lambda D/a$ ; la figure 14 réellement observée est la **superposition incohérente** de tous ces systèmes. Au centre ($x = 0$) toutes les franges sont en phase, mais quand $|x|$ augmente, les franges de longueurs d'onde différentes se décalent les unes par rapport aux autres : le contraste diminue et les maxima s'élargissent.

### Q36
#### Solution
Au point M, l'ordre d'interférences vaut $p(M) = \delta(M)/\lambda$ : il dépend de la longueur d'onde. Critère semi-quantitatif : les franges restent contrastées tant que la variation de l'ordre entre le centre du spectre ($\lambda_m$) et son bord ($\lambda_m \pm \Delta\lambda/2$) reste inférieure à $1/2$ ; au-delà, les franges brillantes d'une composante tombent sur les franges sombres d'une autre. Comme $\left|\frac{dp}{d\lambda}\right| = \frac{\delta}{\lambda^2}$ :
$$|\Delta p| = \frac{\delta(M)}{\lambda_m^2}\,\frac{\Delta\lambda}{2} \le \frac{1}{2}$$
soit $\delta(M) \le l_C$ avec
$$\boxed{l_C = \frac{\lambda_m^2}{\Delta\lambda}}$$
Cette grandeur s'appelle la **longueur de cohérence** (temporelle) de la source. Numériquement, $l_C \approx 2{,}8^2/2 \approx 4$ pm.

### Q37
#### Solution
En incidence normale, la différence de marche entre deux fentes consécutives vaut, au point d'abscisse $x \ll D$, $\delta \simeq a\sin\theta \simeq a\,x/D$ (Q30, Q32). La condition $|\delta| \le l_C$ donne :
$$\boxed{|x| \le \frac{D\,l_C}{a} = \frac{D\,\lambda_m^2}{a\,\Delta\lambda}}$$
Application numérique, avec $\lambda_m \approx 2{,}8$ pm et $\Delta\lambda \approx 2$ pm ($l_C \approx 4$ pm) :
$$|x| \le \frac{1{,}25\times4\times10^{-12}}{1{,}0\times10^{-7}} \approx 5\times10^{-5}\ \mathrm{m} = 50\ \mu\mathrm{m}$$
Autrement dit $|p| \le \lambda_m/\Delta\lambda \approx 1{,}4$ : seuls l'ordre 0 et les ordres $\pm 1$ (à $\pm 35\ \mu$m) restent contrastés, les ordres $\pm 2$ (à $\pm 70\ \mu$m) sont brouillés. C'est bien ce que montre la figure 12 : un pic central, deux pics latéraux vers $\pm 30\ \mu$m, puis une décroissance sans autre pic au-delà d'environ $\pm 50\ \mu$m.

### Q38
#### Solution
Plus la température du four est élevée, plus les molécules sont rapides (agitation thermique : vitesses en $\sqrt{T}$) : la distribution de la figure 11 se décale vers les grandes vitesses et s'élargit, sa largeur relative $\Delta v/v_m$ restant du même ordre. La longueur d'onde moyenne $\lambda_m = h/(mv_m)$ diminue, et avec elle la longueur de cohérence $l_C = \lambda_m^2/\Delta\lambda \simeq \lambda_m\,v_m/\Delta v$, de plus en plus **courte**. Les pics se resserrent ($\Delta x = \lambda_m D/a$) et la zone de bon contraste $|x| \le D\,l_C/a$ se réduit : à température trop élevée, les franges ne sont plus séparées par le détecteur et la figure d'interférences disparaît. De plus, une molécule chaude interagit davantage avec son environnement (émission de rayonnement thermique, collisions avec le gaz résiduel) : ces interactions renseignent sur le chemin suivi et détruisent la cohérence entre les ondes issues des différentes fentes (décohérence).

## Bilan

- **Corde vibrante** : PFD sur un tronçon + petits angles (H4) → équation de d'Alembert, $c = \sqrt{T_0/\mu}$ (unité m/s) ; ondes stationnaires, $\omega_n = n\pi c/L$, $f_1 = \frac{1}{2L}\sqrt{T_0/\mu}$ (Q1–Q7) ; spectre : harmoniques de $f_1 \approx 247$ Hz, donc corde 5, modes impairs dominants $n = 3$, $1$ et $7$ (Q8–Q9) ; tension des cordes $T_0 = \pi\rho L^2 d^2 f_1^2 \approx 5$–$11$ N par corde, soit $\approx 5{,}8$ kgf au total (Q10).
- **Puits quantique infini** : Schrödinger stationnaire à $V=0$, $\varphi(0)=\varphi(L)=0$ et normalisation, $\varphi_n(x) = \sqrt{2/L}\sin(n\pi x/L)$, $E_n = n^2\pi^2\hbar^2/(2mL^2)$ (Q11–Q15) ; pour un électron et $L \approx 1{,}9$ nm, $E_1 \approx 0{,}11$ eV contre 68 meV sur la figure 3(b) : le puits réel est de profondeur finie (Q16).
- **Atomes de néon froids** : $m^* = M/N_A \approx 3{,}3\times10^{-26}$ kg, $v_f = \sqrt{2g\ell} \approx 1{,}2$ m/s, $\lambda = h/(m^*v_f) \approx 16$ nm ; tache de diffraction $2\lambda D/b \approx 1{,}8$ mm $\gg 20\ \mu$m (résolution MPC) ; interfrange $i_{th} = \lambda D/a \approx 0{,}31$ mm, ramené à $i_{th}' \approx 0{,}24$ mm par la correction de chute libre ($\alpha = D/\ell \approx 1{,}5$), en accord avec $i_{exp} \approx 0{,}2$ à $0{,}25$ mm (Q17–Q21).
- **Davisson et Germer** : plan chargé $\vec{E} = \pm\frac{\sigma}{2\varepsilon_0}\vec{u}_z$ (symétries + Gauss), deux plans opposés $\vec{E} = -\frac{\sigma}{\varepsilon_0}\vec{u}_z$ entre les armatures, $\mathcal{E}_p = qV + K$ (Q22–Q26) ; $v_0 = \sqrt{2eU/m_e} \approx 4{,}4\times10^6$ m/s (non relativiste), $\lambda \approx 0{,}17$ nm, réseau superficiel $a\sin\theta = k\lambda$ avec $\theta_{max} = 50°$, $a \approx 0{,}22$ nm (Q27–Q29).
- **Réseaux et fullerène** : $\delta = a(\sin\theta - \sin\theta_0)$, $\sin\theta_k - \sin\theta_0 = k\lambda/a$ ; en incidence normale $\Delta x = \lambda D/a$ (Q30–Q32) ; C60 : $m \approx 1{,}2\times10^{-24}$ kg, $\lambda_m \approx 2{,}8$ pm ($v_m \approx 200$ m/s), $\Delta x \approx 35$ μm pour environ 30 μm mesurés (Q33–Q34).
- **Cohérence** : un élargissement spectral $\Delta\lambda \approx 2$ pm brouille les franges ; le contraste reste bon si $\delta \le l_C = \lambda_m^2/\Delta\lambda \approx 4$ pm (longueur de cohérence), soit $|x| \le D\,l_C/a \approx 50$ μm : seuls les ordres 0 et $\pm 1$ sont visibles (Q35–Q38).
- **Lectures de figures** : les valeurs tirées des figures 2, 3(a), 7, 11 et 12 sont lues à l'œil ; seul leur ordre de grandeur est significatif.
