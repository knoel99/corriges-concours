# Mines-Ponts MP — Physique 1 2016 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Physique I du concours commun Mines-Ponts, filière MP, session 2016 (durée 3 h, calculatrice autorisée, énoncé de 7 pages). Le sujet modélise le comportement dynamique de la passerelle du **Millennium Bridge** (Londres), qui s'est mise à osciller fortement le jour de son inauguration. Il comporte **trois parties et 19 questions** :

- **Partie I — Oscillateur simple (Q1–Q9)** : oscillateur masse-ressort-amortisseur (équation canonique, régimes libre et forcé), fonction de transfert et résonance, lecture d'un diagramme de Bode, acquisition et analyse spectrale du signal de marche d'un piéton (résolution, fréquence de Nyquist), explication du problème du Millennium Bridge et justification des amortisseurs harmoniques ;
- **Partie II — Système élastique continu (Q10–Q13)** : barre élastique en traction (loi de Hooke, équation des ondes longitudinales), puis modèle de la corde vibrante (tension uniforme, équation de d'Alembert) ;
- **Partie III — Modèle de la poutre élancée (Q14–Q19)** : équation d'Euler-Bernoulli (terme en $\partial^4 y/\partial x^4$), ondes stationnaires, modes propres d'une poutre en appui simple, application numérique aux trois travées du Millennium Bridge (modes verticaux et latéraux, risque de résonance avec les piétons).

**Limite de la source** : l'énoncé a été extrait en texte sans OCR ; les figures 2, 3, 4 et 6 sont des images partiellement illisibles. Pour les questions qui s'y appuient (Q5, Q8, Q18), la méthode est donnée et la réponse déductible du texte est indiquée, avec la limite signalée (voir la revue).

## Partie I — Oscillateur simple

### Q1
#### Solution

Bilan des actions sur la masse $m$ : poids $-mg\,\vec{u_x}$, force de rappel du ressort $-k(\ell-\ell_0)\vec{u_x}$ avec $\ell=x$, force de frottement $-\alpha\dot{x}\vec{u_x}$. La relation fondamentale de la dynamique, projetée sur $\vec{u_x}$ dans le référentiel galiléen, s'écrit :

$$m\ddot{x}=-k(x-\ell_0)-\alpha\dot{x}-mg$$

La position d'équilibre $\tilde{x}$ annule le second membre à vitesse nulle :

$$\tilde{x}=\ell_0-\frac{mg}{k}$$

soit $\tilde{x}=\ell_0-g/\omega_0^2$ avec $\omega_0^2=k/m$. En posant $X=x-\tilde{x}$, les termes constants se compensent :

$$\boxed{\ddot{X}+2\xi\omega_0\dot{X}+\omega_0^2 X=0}$$

avec la pulsation propre

$$\boxed{\omega_0=\sqrt{\frac{k}{m}}}$$

et le coefficient d'amortissement réduit (sans dimension)

$$\boxed{\xi=\frac{\alpha}{2m\omega_0}}$$

($2\xi\omega_0=\alpha/m$, soit aussi $\xi=\alpha/(2\sqrt{km})$ ; le facteur de qualité vaut $Q=1/(2\xi)$).

### Q2
#### Solution

**Cas $\xi=0$** : oscillateur harmonique non amorti,

$$\boxed{X(t)=X_0\cos\omega_0 t+\frac{V_0}{\omega_0}\sin\omega_0 t}$$

période $T_0=2\pi/\omega_0$, amplitude constante $\sqrt{X_0^2+V_0^2/\omega_0^2}$.

**Cas $0<\xi<1$** : régime pseudo-périodique, de pseudo-pulsation

$$\omega_p=\omega_0\sqrt{1-\xi^2}$$

$$\boxed{X(t)=e^{-\xi\omega_0 t}\left[X_0\cos\omega_p t+\frac{V_0+\xi\omega_0 X_0}{\omega_p}\sin\omega_p t\right]}$$

pseudo-période $T_p=2\pi/\omega_p>T_0$, enveloppes exponentielles $\pm e^{-\xi\omega_0 t}$, décrément logarithmique :

$$\delta=\xi\omega_0 T_p$$

soit $\delta=\frac{2\pi\xi}{\sqrt{1-\xi^2}}$.

**Vent** : la force $\vec{F_v}=\beta\dot{x}\,\vec{u_x}$ ajoute $+\beta\dot{X}/m$ au second membre :

$$\ddot{X}+\left(2\xi\omega_0-\frac{\beta}{m}\right)\dot{X}+\omega_0^2 X=0$$

Si $\beta>\alpha=2\xi\omega_0 m$, l'amortissement effectif devient négatif : les oscillations sont auto-entretenues et leur amplitude croît exponentiellement (instabilité aéroélastique) jusqu'à ce que les non-linéarités limitent le mouvement. **Conséquence possible : des oscillations de grande amplitude entretenues par le vent**, du même type que celles observées sur le Millennium Bridge.

### Q3
#### Solution

Le forçage piéton s'écrit $\vec{F}(t)=-(F_0+F_1\cos\omega t)\vec{u_x}$ (vecteurs orientés selon $-\vec{u_x}$, $F_1=0{,}4F_0$) :

$$m\ddot{x}=-k(x-\ell_0)-\alpha\dot{x}-mg-F_0-F_1\cos\omega t$$

La composante statique $F_0$ ne fait que translater la position d'équilibre : en posant $Y=X+\dfrac{F_0}{m\omega_0^2}$, les termes constants se compensent :

$$\boxed{\ddot{Y}+2\xi\omega_0\dot{Y}+\omega_0^2 Y=-\frac{F_1}{m}\cos\omega t}$$

En représentation complexe, $\underline{Y}=Y_m e^{i\omega t}$ et $\underline{E}=\frac{1}{m}\underline{F_1}$ (au signe près, sans effet sur le module) :

$$(\omega_0^2-\omega^2+2i\xi\omega_0\omega)\underline{Y}=\underline{E}$$

d'où la fonction de transfert :

$$\boxed{H(\omega)=\frac{\underline{Y}}{\underline{E}}=\frac{1}{\omega_0^2-\omega^2+2i\xi\omega_0\omega}}$$

Avec $\Omega=\omega/\omega_0$ :

$$\boxed{H=\frac{1/\omega_0^2}{1-\Omega^2+2i\xi\Omega}}$$

### Q4
#### Solution

$$|H|^2=\frac{1/\omega_0^4}{(1-\Omega^2)^2+4\xi^2\Omega^2}$$

Le dénominateur admet un minimum en $\Omega_r>0$ si et seulement si :

$$\boxed{\xi<\frac{1}{\sqrt{2}}}$$

La résonance d'amplitude a alors lieu pour

$$\boxed{\omega_r=\omega_0\sqrt{1-2\xi^2}}$$

et le gain à la résonance vaut

$$|H|(\omega_r)=\frac{1/\omega_0^2}{2\xi\sqrt{1-\xi^2}}$$

soit, dans la limite $\xi^2\ll1$ :

$$\boxed{|H|(\omega_r)\approx\frac{1}{2\xi\omega_0^2}}$$

### Q5
#### Solution

Méthode de lecture sur la courbe 1 (sans amortisseur) de la figure 3 : l'abscisse du pic de résonance donne $\omega_0$ ; la hauteur du pic au-dessus du plateau basse fréquence (où $|H|\approx1/\omega_0^2$) vaut $20\log_{10}\frac{1}{2\xi}$.

Lecture graphique : pic vers $\omega\approx6$ rad/s et hauteur $\approx20$ dB au-dessus du plateau, d'où $20\log_{10}\frac{1}{2\xi}\approx20$, soit $\frac{1}{2\xi}\approx10$ :

$$\boxed{\omega_0\approx6\ \text{rad}\cdot\text{s}^{-1}}$$

$$\boxed{\xi\approx5\times10^{-2}}$$

(ordres de grandeur ; $f_0=\omega_0/2\pi\approx1$ Hz est cohérent avec l'introduction : oscillations « de l'ordre du hertz »).

### Q6
#### Solution

Si la fréquence de l'action périodique coïncide avec une fréquence propre de la structure, la résonance amplifie la réponse d'un facteur $\approx1/(2\xi)$ par rapport au régime quasi statique : avec un faible amortissement, les amplitudes deviennent très grandes, ce qui provoque inconfort, panique des usagers, fatigue du matériau et éventuellement la ruine de l'ouvrage. Connaître les fréquences de résonance permet de s'en écarter (géométrie, masse, raideur), d'ajouter de l'amortissement, ou de limiter les excitations dangereuses (pas synchronisés, etc.).

### Q7
#### Solution

Tout capteur transformant la charge du pied (ou ses effets) en signal électrique convient : **plateforme de force à jauges de déformation** montées en pont de Wheatstone, **capteur piézoélectrique**, **capteur de pression** (par exemple capacitif) intégré au revêtement, ou **accéléromètre** fixé sur le tablier (mesure indirecte de la sollicitation).

### Q8
#### Solution

$N=300$ points équirépartis sur $[t_{min},t_{max}]$, de durée $T=t_{max}-t_{min}$ : pas d'échantillonnage $\Delta t=T/(N-1)$, fréquence d'échantillonnage $f_e=(N-1)/T$, résolution spectrale $\Delta f=1/T$, fréquence de Nyquist $f_N=f_e/2$.

| Spectre | $T$ (s) | $\Delta f$ (Hz) | $f_e$ (Hz) | $f_N$ (Hz) | Exploitable ? |
|---|---|---|---|---|---|
| 1 | 179 | $5{,}6\times10^{-3}$ | 1,67 | 0,84 | non : bande insuffisante |
| 2 | 26 | $3{,}8\times10^{-2}$ | 11,5 | 5,8 | oui, le plus pertinent |
| 3 | 89 | $1{,}1\times10^{-2}$ | 3,36 | 1,7 | limite : bande à peine suffisante |
| 4 | 9 | 0,111 | 33,2 | 16,6 | oui, mais résolution grossière |

Les signaux, similaires mais non strictement périodiques, donnent des spectres avec fuite spectrale : une fenêtre trop longue (spectre 1) tronque le spectre utile au-delà de 0,84 Hz et mélange des régimes non stationnaires ; une fenêtre trop courte (spectre 4) élargit les pics ($\Delta f=0{,}11$ Hz). Le **spectre 2** (27 s) réalise le meilleur compromis résolution ($0{,}04$ Hz) / bande ($5{,}8$ Hz) et est le plus pertinent.

Les spectres font apparaître un pic fondamental et son harmonique :

$$\boxed{f_{\text{cycle}}\approx1\ \text{Hz}}$$

$$\boxed{f_{\text{pas}}\approx2\ \text{Hz}}$$

**Qualitativement prévisible : oui**, par la lecture des périodes sur la figure 2 (charge combinée de période $\approx1$ s ; charge par pied de période $\approx0{,}5$ s).

### Q9
#### Solution

D'après la Q5, la fréquence propre du modèle du Millennium Bridge avant travaux est $f_0\approx1$ Hz, avec un amortissement très faible ($\xi\approx5\,\%$). Or la marche des piétons exerce une composante latérale périodique de fréquence $\approx1$ Hz (un balancement latéral par cycle de marche, Q8) : la coïncidence entre excitation et résonance, amplifiée par le gain $1/(2\xi)\approx10$ (soit $\approx20$ dB, courbe 1 de la figure 3), a produit les oscillations latérales observées (amplitude $\approx75$ mm à $\approx1$ Hz). Les **amortisseurs harmoniques** (amortisseurs visqueux) installés ensuite ont augmenté l'amortissement effectif : la courbe 2 de la figure 3 ne présente plus de pic de résonance, et la réponse à $\omega_0$ est ramenée au niveau quasi statique. **L'installation d'amortisseurs harmoniques a donc supprimé la résonance et résolu le problème.**

## Partie II — Système élastique continu

### Q10
#### Solution

Loi de Hooke : $F=ES\,\Delta L/L$, donc $E=FL/(S\,\Delta L)$. Par analyse dimensionnelle :

$$[E]=\frac{\mathrm{N}\cdot\mathrm{m}}{\mathrm{m}^2\cdot\mathrm{m}}$$

soit $\mathrm{N}\cdot\mathrm{m}^{-2}$.

L'unité SI du module d'Young est donc le pascal :

$$\boxed{[E]=\mathrm{Pa}}$$

soit $\mathrm{kg}\cdot\mathrm{m}^{-1}\cdot\mathrm{s}^{-2}$ en unités de base. Un module d'Young est une contrainte (force par unité de surface) divisée par une déformation relative sans dimension : c'est bien une pression.

### Q11
#### Solution

La tranche $[x,x+dx]$ au repos a pour longueur déformée $d\ell=dx+\frac{\partial X}{\partial x}dx$ (à l'ordre 1 en $\partial X/\partial x$), d'où la variation relative de longueur :

$$\frac{d\ell-dx}{dx}=\frac{\partial X}{\partial x}$$

La loi de Hooke donne la force de traction exercée par la partie droite (côté des $x$ croissants) sur la partie gauche :

$$
\vec{F}(x,t)=ES\frac{\partial X}{\partial x}\vec{u_x}$$

La PFD appliquée à la tranche, de masse $\rho S\,dx$, projetée sur $\vec{u_x}$ :

$$\rho S\,dx\,\frac{\partial^2 X}{\partial t^2}=F(x+dx,t)-F(x,t)$$

soit, par développement de Taylor à l'ordre 1 en $x+dx$ :

$$\rho S\,dx\,\frac{\partial^2 X}{\partial t^2}=\frac{\partial F}{\partial x}\,dx$$

d'où l'équation aux dérivées partielles :

$$\boxed{\frac{\partial^2 X}{\partial t^2}=\frac{E}{\rho}\frac{\partial^2 X}{\partial x^2}}$$

C'est l'équation de d'Alembert, de célérité $c=\sqrt{E/\rho}$ (ondes longitudinales dans la barre).

### Q12
#### Solution

Appliquons la PFD au tronçon de corde, de masse $\mu\,d\ell$ avec $d\ell=\sqrt{dx^2+dy^2}$, en projection horizontale : les déplacements étant purement verticaux, l'accélération horizontale est nulle, donc

$$T(x+dx)\cos\alpha(x+dx)-T(x)\cos\alpha(x)=0$$

Le produit $T\cos\alpha$ est indépendant de $x$. Aux petits angles, $\cos\alpha\approx1$, donc :

$$\boxed{T(x,t)=T_0\quad\text{indépendant de }x}$$

### Q13
#### Solution

Projection verticale de la PFD sur le même tronçon :

$$\mu\,d\ell\,\frac{\partial^2 y}{\partial t^2}=T(x+dx)\sin\alpha(x+dx)-T(x)\sin\alpha(x)$$

avec $T=T_0$, $\sin\alpha\approx\tan\alpha=\frac{\partial y}{\partial x}$ et $d\ell\approx dx$ (petites pentes) :

$$\mu\frac{\partial^2 y}{\partial t^2}=T_0\frac{\partial^2 y}{\partial x^2}$$

$$\boxed{\frac{\partial^2 y}{\partial t^2}=c_\ell^2\frac{\partial^2 y}{\partial x^2}}$$

avec la célérité

$$\boxed{c_\ell=\sqrt{\frac{T_0}{\mu}}}$$

## Partie III — Modèle de la poutre élancée

### Q14
#### Solution

Des solutions de la forme $y(x,t)=f(x)g(t)$ sont des **ondes stationnaires** (modes propres de la structure). De telles ondes apparaissent dans les poutres élancées ($h\ll L$) en **petits déplacements** ($y\ll h$ et $y\ll b$), pour un matériau homogène à comportement **élastique linéaire** (hypothèse d'Euler-Bernoulli : les sections droites restent planes et perpendiculaires à la ligne moyenne), en l'absence d'amortissement et de pesanteur (négligée ici). L'équation de la poutre est dispersive ($\omega\propto k^2$) : les ondes progressives monochromatiques existent, mais les solutions à variables séparées sont des ondes stationnaires.

### Q15
#### Solution

En substituant $y=f(x)g(t)$ dans $\rho S\,\partial_t^2 y+IE\,\partial_x^4 y=0$ :

$$\frac{\ddot{g}}{g}=-\frac{IE}{\rho S}\frac{f''''}{f}$$

Les deux membres, fonctions respectivement de $t$ et de $x$, sont égaux à une même constante, notée $-\omega^2$ (constante de séparation). L'équation temporelle est

$$\ddot{g}+\omega^2 g=0$$

de solution $g(t)=A\cos\omega t+B\sin\omega t$ : **$g$ est périodique de pulsation $\omega$**. L'équation spatiale est $f''''=\beta^4 f$ avec $\beta^4=\rho S\omega^2/(IE)$. Il faut 4 constantes pour $f$ (équation d'ordre 4) et 2 pour $g$ (ordre 2), soit au total :

$$\boxed{6\ \text{constantes d'intégration}}$$

fixées par les 4 conditions aux limites et les 2 conditions initiales.

### Q16
#### Solution

L'équation $f''''-\beta^4 f=0$ admet l'équation caractéristique $r^4=\beta^4$, de racines $r=\pm\beta$ et $r=\pm i\beta$, d'où :

$$\boxed{f(x)=A\cos(\beta x)+B\sin(\beta x)+C\cosh(\beta x)+D\sinh(\beta x)}$$

avec

$$\boxed{\beta=\left(\frac{\rho S\,\omega^2}{IE}\right)^{1/4}}$$

### Q17
#### Solution

Conditions aux limites de l'appui simple : $f(0)=f(L)=0$ et $f''(0)=f''(L)=0$. Elles donnent $A+C=0$ et $-A+C=0$, donc $A=C=0$ ; puis $B\sin(\beta L)+D\sinh(\beta L)=0$ et $-B\sin(\beta L)+D\sinh(\beta L)=0$, d'où $D=0$ et $\sin(\beta L)=0$, soit $\beta_n L=n\pi$ avec $n$ entier positif. Comme $\omega^2=\frac{IE}{\rho S}\beta^4$ :

$$\boxed{\omega_n=\frac{n^2\pi^2}{L^2}\sqrt{\frac{IE}{\rho S}}}$$

pour $n=1,2,3,\ldots$ La déformée modale est $f_n(x)=B\sin(n\pi x/L)$ : le mode $n$ comporte $n$ ventres.

### Q18
#### Solution

Parmi les modes a–h représentés sur la figure 6, ceux qui correspondent à l'étude en appui simple sont ceux dont **les deux extrémités sont des nœuds** ($y=0$ en $x=0$ et en $x=L$). Pour chacun de ces modes, l'entier $n$ est le **nombre de ventres** de la déformée : un ventre central donne $n=1$, deux ventres séparés par un nœud médian donnent $n=2$, trois ventres donnent $n=3$, etc.

### Q19
#### Solution

Données : $S=bh=4\times1{,}07=4{,}28\ \mathrm{m^2}$ ; flexion verticale, $I=\frac{bh^3}{12}\approx0{,}408\ \mathrm{m^4}$ ; $\rho S\approx1{,}16\times10^4\ \mathrm{kg}\cdot\mathrm{m}^{-1}$, d'où $\sqrt{\frac{IE}{\rho S}}\approx1{,}56\times10^3\ \mathrm{m^2}\cdot\mathrm{s}^{-1}$. Pour une travée $L$ en appui simple :

$$f_n=\frac{\omega_n}{2\pi}$$

soit $f_n=\frac{n^2\pi}{2L^2}\sqrt{\frac{IE}{\rho S}}$.

**Modes verticaux** :

| Travée | $f_1$ | $f_2$ | $f_3$ | $f_4$ |
|---|---|---|---|---|
| $L_1=70$ m | 0,50 Hz | 2,0 Hz | 4,5 Hz | 8,0 Hz |
| $L_2=144$ m | 0,12 Hz | 0,47 Hz | 1,06 Hz | 1,89 Hz |
| $L_3=108$ m | 0,21 Hz | 0,84 Hz | 1,89 Hz | 3,4 Hz |

**Modes latéraux** (flexion dans le sens de la largeur $b$, inertie $I_{\mathrm{lat}}=\frac{hb^3}{12}\approx5{,}71\ \mathrm{m^4}$, d'où $\sqrt{\frac{IE_{\mathrm{lat}}}{\rho S}}\approx5{,}84\times10^3\ \mathrm{m^2}\cdot\mathrm{s}^{-1}$) :

| Travée | $f_1$ | $f_2$ |
|---|---|---|
| $L_1=70$ m | 1,87 Hz | 7,5 Hz |
| $L_2=144$ m | 0,44 Hz | 1,77 Hz |
| $L_3=108$ m | 0,79 Hz | 3,1 Hz |

Le forçage piéton se situe vers 1–2 Hz (Q8). **Oui : des modes de vibration transversale du Millennium Bridge sont susceptibles d'entrer en résonance avec des piétons.** En vertical, le mode $n=3$ de la travée centrale ($L_2=144$ m, $f\approx1{,}06$ Hz), les modes $n=4$ de $L_2$ et $n=3$ de $L_3$ ($f\approx1{,}9$ Hz) et le mode $n=2$ de $L_1$ ($f\approx2{,}0$ Hz) tombent dans la bande du forçage. En latéral, le mode $n=1$ de $L_1$ ($1{,}87$ Hz), le mode $n=2$ de $L_2$ ($1{,}77$ Hz) et le mode $n=1$ de $L_3$ ($0{,}79$ Hz) encadrent la fréquence de balancement latéral des piétons ($\approx1$ Hz). Avec l'amortissement faible lu en Q5 ($\xi\approx5\,\%$), ces résonances sont fortement amplifiées : c'est précisément le mécanisme des oscillations latérales observées (amplitude $\approx75$ mm à $\approx1$ Hz).

## Bilan

- **Oscillateur amorti forcé** : équation canonique $\ddot X+2\xi\omega_0\dot X+\omega_0^2X=0$ avec $\omega_0=\sqrt{k/m}$ et $\xi=\alpha/(2\sqrt{km})$ ; régimes harmonique ($\xi=0$) et pseudo-périodique ($0<\xi<1$, $\omega_p=\omega_0\sqrt{1-\xi^2}$) ; un « amortissement négatif » (vent, $\beta>\alpha$) provoque des oscillations auto-entretenues. Fonction de transfert $H=1/(\omega_0^2-\omega^2+2i\xi\omega_0\omega)$, résonance d'amplitude si $\xi<1/\sqrt2$ à $\omega_r=\omega_0\sqrt{1-2\xi^2}$, gain $\approx1/(2\xi\omega_0^2)$.
- **Signaux** : $N$ points sur une durée $T$ donnent résolution $\Delta f=1/T$ et fréquence de Nyquist $f_N=(N-1)/(2T)$ ; il faut un compromis résolution/bande. La marche d'un piéton a un spectre vers 1 Hz (cycle de marche) et 2 Hz (appuis de pied).
- **Ondes dans les milieux continus** : barre élastique $\partial_t^2X=\frac{E}{\rho}\partial_x^2X$ ; corde $\partial_t^2y=\frac{T_0}{\mu}\partial_x^2y$ (tension uniforme aux petits angles).
- **Poutre d'Euler-Bernoulli** : $\rho S\,\partial_t^2y+IE\,\partial_x^4y=0$, équation dispersive, ondes stationnaires $y=f(x)g(t)$ ; appui simple : $\omega_n=\frac{n^2\pi^2}{L^2}\sqrt{\frac{IE}{\rho S}}$, déformée en $\sin(n\pi x/L)$. Application au Millennium Bridge : plusieurs modes verticaux et latéraux des travées de 70, 144 et 108 m tombent dans la bande 1–2 Hz du forçage piéton → résonance possible, conforme au désordre observé.
- **Limites** : figures 2, 3, 4 et 6 partiellement illisibles en extraction texte ; lectures graphiques (Q5, Q8) données par la méthode avec les valeurs déduites du texte, et Q18 traité par le critère (nœuds aux extrémités, nombre de ventres) ; voir la revue.
