# Mines-Ponts MP — Physique 1 2016 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/d2e3510ecb4468957e5bc3c2053b023a3a68edac#diff-646cfe58dc6c1b3a692358e09ddd8b8abe22b996b1f060a14cbd04206f6b7c85) |

## Présentation du sujet

Épreuve de Physique I du concours commun Mines-Ponts, filière MP, session 2016 (durée 3 h, calculatrice autorisée, énoncé de 7 pages). Le sujet modélise le comportement dynamique de la passerelle du **Millennium Bridge** (Londres), qui s'est mise à osciller fortement le jour de son inauguration. Il comporte **trois parties et 19 questions** :

- **Partie I — Oscillateur simple (Q1–Q9)** : oscillateur masse-ressort-amortisseur (équation canonique, régimes libre et forcé), fonction de transfert et résonance, lecture d'un diagramme de Bode, acquisition et analyse spectrale du signal de marche d'un piéton (résolution, fréquence de Nyquist), explication du problème du Millennium Bridge et justification des amortisseurs harmoniques ;
- **Partie II — Système élastique continu (Q10–Q13)** : barre élastique en traction (loi de Hooke, équation des ondes longitudinales), puis modèle de la corde vibrante (tension uniforme, équation de d'Alembert) ;
- **Partie III — Modèle de la poutre élancée (Q14–Q19)** : équation d'Euler-Bernoulli (terme en $\partial^4 y/\partial x^4$), ondes stationnaires, modes propres d'une poutre en appui simple, application numérique aux trois travées du Millennium Bridge (modes verticaux et latéraux, risque de résonance avec les piétons).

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

Les racines de l'équation caractéristique sont $-\xi\omega_0\pm i\omega_p$. La condition sur la position fixe à $X_0$ le coefficient du cosinus. Pour le coefficient $B_p$ du sinus, la condition sur la vitesse donne $V_0=-\xi\omega_0 X_0+\omega_p B_p$.

$$\boxed{X(t)=e^{-\xi\omega_0 t}\left[X_0\cos\omega_p t+\frac{V_0+\xi\omega_0 X_0}{\omega_p}\sin\omega_p t\right]}$$

La pseudo-période vaut $T_p=2\pi/\omega_p>T_0$. Les enveloppes sont $\pm R\,e^{-\xi\omega_0 t}$ avec

$$R=\sqrt{X_0^2+\left(\frac{V_0+\xi\omega_0 X_0}{\omega_p}\right)^2}$$

Le décrément logarithmique vaut

$$\delta=\xi\omega_0 T_p$$

soit $\delta=\frac{2\pi\xi}{\sqrt{1-\xi^2}}$.

**Vent** : la force $\vec{F_v}=\beta\dot{x}\,\vec{u_x}$ ajoute $+\beta\dot{X}/m$ au second membre :

$$\ddot{X}+\left(2\xi\omega_0-\frac{\beta}{m}\right)\dot{X}+\omega_0^2 X=0$$

Si $\beta<\alpha$, le mouvement reste amorti. Pour $\beta=\alpha$, le vent compense exactement les pertes.

Si $\beta>\alpha$, l'amortissement effectif devient négatif et **l'équilibre est instable**. Pour $0<\beta-\alpha<2m\omega_0$, les racines sont complexes de partie réelle $(\beta-\alpha)/(2m)>0$. L'amplitude des oscillations croît alors exponentiellement dans le modèle linéaire. Au-delà de ce régime, les racines sont réelles positives et la divergence se fait sans oscillations.

### Q3
#### Solution

Le forçage piéton s'écrit $\vec{F}(t)=-(F_0+F_1\cos\omega t)\vec{u_x}$ (vecteurs orientés selon $-\vec{u_x}$, $F_1=0{,}4F_0$) :

$$m\ddot{x}=-k(x-\ell_0)-\alpha\dot{x}-mg-F_0-F_1\cos\omega t$$

La composante statique $F_0$ ne fait que translater la position d'équilibre : en posant $Y=X+\dfrac{F_0}{m\omega_0^2}$, les termes constants se compensent :

$$\boxed{\ddot{Y}+2\xi\omega_0\dot{Y}+\omega_0^2 Y=-\frac{F_1}{m}\cos\omega t}$$

On prend pour excitation la projection sur l'axe ascendant, avec $F_1=0{,}4F_0>0$ et $\omega=2\pi f$.

$$\underline E=\frac{\underline{F_1}}{m}=-\frac{F_1}{m}e^{i\omega t}$$

Avec $\underline{Y}=Y_m e^{i\omega t}$, l'équation devient

$$(\omega_0^2-\omega^2+2i\xi\omega_0\omega)\underline{Y}=\underline{E}$$

d'où la fonction de transfert :

$$\boxed{H(\omega)=\frac{\underline{Y}}{\underline{E}}=\frac{1}{\omega_0^2-\omega^2+2i\xi\omega_0\omega}}$$

Avec $\Omega=\omega/\omega_0$ :

$$\boxed{H=\frac{1/\omega_0^2}{1-\Omega^2+2i\xi\Omega}}$$

Avec la convention opposée $\underline E_+=(F_1/m)e^{i\omega t}$, le rapport $\underline Y/\underline E_+$ vaudrait $-H$. Le module est le même, la phase diffère de $\pi$.

### Q4
#### Solution

$$|H|^2=\frac{1/\omega_0^4}{(1-\Omega^2)^2+4\xi^2\Omega^2}$$

Le dénominateur $D(\Omega)=(1-\Omega^2)^2+4\xi^2\Omega^2$ vérifie

$$D'(\Omega)=4\Omega(\Omega^2+2\xi^2-1)$$

Pour $\Omega>0$, cette dérivée passe du signe négatif au signe positif si et seulement si

$$\boxed{\xi<\frac{1}{\sqrt{2}}}$$

Sinon, le minimum est en $\Omega=0$. Dans le cas résonant, la racine positive de $D'$ donne

$$\boxed{\omega_r=\omega_0\sqrt{1-2\xi^2}}$$

et le gain à la résonance vaut

$$|H|(\omega_r)=\frac{1/\omega_0^2}{2\xi\sqrt{1-\xi^2}}$$

soit, dans la limite $\xi^2\ll1$ :

$$\boxed{|H|(\omega_r)\approx\frac{1}{2\xi\omega_0^2}}$$

### Q5
#### Solution

La figure 3 donne le gain normalisé $20\log_{10}(\omega_0^2|H|)$ en décibels. Le maximum de la courbe 1 se lit à $\omega_r\simeq12{,}2\ \mathrm{rad\,s^{-1}}$, pour un gain de $9\ \mathrm{dB}$.

D'après la Q4, si $\xi^2\ll1$, la pulsation du pic est proche de $\omega_0$ et

$$\frac{1}{2\xi}\simeq10^{9/20}\simeq2{,}8$$

$$\boxed{\xi\simeq0{,}18\ \text{(ordre de grandeur }10^{-1}\text{)}}$$

$$\boxed{\omega_0\simeq\omega_r\simeq12\ \mathrm{rad\,s^{-1}}}$$

En conservant le décalage du pic, $\omega_0=\omega_r/\sqrt{1-2\xi^2}\simeq12{,}6\ \mathrm{rad\,s^{-1}}$, soit $f_0\simeq2\ \mathrm{Hz}$.

### Q6
#### Solution

Si la fréquence de l'action périodique coïncide avec une fréquence propre de la structure, la résonance amplifie la réponse d'un facteur $\approx1/(2\xi)$ par rapport au régime quasi statique : avec un faible amortissement, les amplitudes deviennent très grandes, ce qui provoque inconfort, panique des usagers, fatigue du matériau et éventuellement la ruine de l'ouvrage. Connaître les fréquences de résonance permet de s'en écarter (géométrie, masse, raideur), d'ajouter de l'amortissement, ou de limiter les excitations dangereuses (pas synchronisés, etc.).

### Q7
#### Solution

Tout capteur transformant la charge du pied (ou ses effets) en signal électrique convient : **plateforme de force à jauges de déformation** montées en pont de Wheatstone, **capteur piézoélectrique**, **capteur de pression** (par exemple capacitif) intégré au revêtement, ou **accéléromètre** fixé sur le tablier (mesure indirecte qui nécessite de connaître la réponse du tablier pour retrouver la force).

### Q8
#### Solution

Les $N=300$ points couvrent une durée $T=t_{\max}-t_{\min}$. En comptant les deux bornes, le pas est $\Delta t=T/(N-1)$.

La fréquence d'échantillonnage vaut $f_e=(N-1)/T$ et la fréquence de Nyquist $f_N=f_e/2$. Le pas en fréquence est $\Delta f=f_e/N\simeq1/T$.

$$
\begin{array}{c|rrrr}
\text{Spectre} & T\ (\mathrm{s}) & \Delta f\ (\mathrm{Hz}) & f_e\ (\mathrm{Hz}) & f_N\ (\mathrm{Hz})\\
\hline
1 & 179 & 0{,}0056 & 1{,}67 & 0{,}84\\
2 & 26 & 0{,}038 & 11{,}5 & 5{,}75\\
3 & 89 & 0{,}011 & 3{,}36 & 1{,}68\\
4 & 9 & 0{,}111 & 33{,}2 & 16{,}6
\end{array}
$$

Le **spectre 4** montre une composante continue due au poids, un pic dominant vers $2\ \mathrm{Hz}$ et des harmoniques vers 4, 6, 8, 10 et 12 Hz. La résolution de $0{,}11\ \mathrm{Hz}$ suffit à séparer ces pics espacés de 2 Hz. Seule cette acquisition couvre toute cette série sans repliement de ces harmoniques.

Au-delà de $f_N$, une fréquence se replie dans la bande observée. Aux instants $t_j=t_{\min}+j/f_e$, ajouter $f_e$ à une fréquence ajoute à la phase $2\pi f_e t_{\min}+2\pi j$, soit un décalage constant modulo $2\pi$. Pour un cosinus, on peut aussi changer le signe de la fréquence en changeant celui de la phase initiale.

- Sur les **spectres 1 et 3**, même le fondamental dépasse $f_N$. Pour une cadence de 2 Hz, son repli à $|2\ \mathrm{Hz}-f_e|$ est prévu vers 0,33 et 1,36 Hz respectivement. On lit environ 0,32 et 1,4 Hz sur les tracés. La composante à 4 Hz se replie également, vers $4\ \mathrm{Hz}-2f_e\simeq0{,}66\ \mathrm{Hz}$ pour le spectre 1 et $4\ \mathrm{Hz}-f_e\simeq0{,}64\ \mathrm{Hz}$ pour le spectre 3.
- Le **spectre 2** permet de préciser les pics à 2 et 4 Hz. Les harmoniques à partir de 6 Hz dépassent sa limite de 5,75 Hz. À la cadence nominale, 6 et 8 Hz se replieraient à 5,5 et 3,5 Hz. Les pics supplémentaires lus vers 5,3 et 3,3 Hz s'en approchent sans coïncider exactement. Les acquisitions diffèrent légèrement.

La figure 2 permettait de prévoir ce résultat. Un même pied reprend appui toutes les secondes environ, mais les deux pieds alternent à un demi-cycle d'intervalle. La charge verticale combinée se répète donc toutes les $0{,}5\ \mathrm{s}$ environ. Sa forme non sinusoïdale explique les harmoniques.

$$\boxed{f_{\text{cycle}}\approx1\ \text{Hz}}$$

$$\boxed{f_{\text{pas}}\approx2\ \text{Hz}}$$

C'est la fréquence des pas qui constitue le fondamental de la charge combinée.

### Q9
#### Solution

La marche impose une force verticale de pulsation $2\pi f_{\text{pas}}\simeq12{,}6\ \mathrm{rad\,s^{-1}}$ (Q8), très proche du pic de la courbe 1, à $12{,}2\ \mathrm{rad\,s^{-1}}$ (Q5). **La marche peut donc exciter la résonance verticale du pont**, surtout si de nombreux piétons marchent en phase.

Vers $12\ \mathrm{rad\,s^{-1}}$, le gain passe d'environ 9 dB à 1 dB avec l'amortisseur harmonique. À excitation égale, l'amplitude est divisée par environ $10^{(9-1)/20}\simeq2{,}5$. La courbe 2 présente deux maxima plus faibles, vers 8 et 15 $\mathrm{rad\,s^{-1}}$, de part et d'autre de la zone sollicitée. **L'amortisseur réduit ainsi la réponse à la cadence de marche.**

La partie I néglige la force horizontale. Elle ne permet donc pas d'expliquer quantitativement les oscillations latérales de 75 mm.

## Partie II — Système élastique continu

### Q10
#### Solution

Le rapport $\Delta L/L$ est sans dimension. D'après la loi de Hooke, $E=(F/S)/(\Delta L/L)$ a donc la dimension d'une pression. Son unité SI est le pascal.

$$\boxed{[E]=\mathrm{Pa}}$$

### Q11
#### Solution

Les extrémités de la tranche $[x,x+dx]$ se déplacent de $X(x,t)$ et $X(x+dx,t)$. Au premier ordre en $dx$,

$$
\begin{aligned}
d\ell&=dx+X(x+dx,t)-X(x,t)\\
&\simeq dx+\frac{\partial X}{\partial x}\,dx
\end{aligned}
$$

La variation relative de longueur est donc

$$\frac{d\ell-dx}{dx}=\frac{\partial X}{\partial x}$$

La loi de Hooke donne la force de traction exercée par la partie droite (côté des $x$ croissants) sur la partie gauche :

$$\vec{F}(x,t)=ES\frac{\partial X}{\partial x}\vec{u_x}$$

Le principe fondamental de la dynamique (PFD) appliqué à la tranche de masse $\rho S\,dx$ donne en projection sur $\vec{u_x}$

$$\rho S\,dx\,\frac{\partial^2 X}{\partial t^2}=F(x+dx,t)-F(x,t)$$

Au premier ordre en $dx$, le développement de $F(x+dx,t)$ autour de $x$ donne

$$\rho S\,dx\,\frac{\partial^2 X}{\partial t^2}=\frac{\partial F}{\partial x}\,dx$$

d'où l'équation aux dérivées partielles :

$$\boxed{\frac{\partial^2 X}{\partial t^2}=\frac{E}{\rho}\frac{\partial^2 X}{\partial x^2}}$$

C'est l'équation de d'Alembert, de célérité $c=\sqrt{E/\rho}$ (ondes longitudinales dans la barre).

### Q12
#### Solution

Appliquons le PFD au tronçon de corde, de masse $\mu\,d\ell$ avec $d\ell=\sqrt{dx^2+dy^2}$, en projection horizontale : les déplacements étant purement verticaux, l'accélération horizontale est nulle, donc

$$T(x+dx)\cos\alpha(x+dx)-T(x)\cos\alpha(x)=0$$

Le produit $T\cos\alpha$ est indépendant de $x$. Aux petits angles, $\cos\alpha\approx1$, donc :

$$\boxed{T(x,t)=T_0\quad\text{indépendant de }x}$$

### Q13
#### Solution

Projection verticale du PFD sur le même tronçon :

$$\mu\,d\ell\,\frac{\partial^2 y}{\partial t^2}=T(x+dx)\sin\alpha(x+dx)-T(x)\sin\alpha(x)$$

avec $T=T_0$, $\sin\alpha\approx\tan\alpha=\frac{\partial y}{\partial x}$ et $d\ell\approx dx$ (petites pentes) :

$$\mu\frac{\partial^2 y}{\partial t^2}=T_0\frac{\partial^2 y}{\partial x^2}$$

$$\boxed{\frac{\partial^2 y}{\partial t^2}=c_\ell^2\frac{\partial^2 y}{\partial x^2}}$$

avec la célérité

$$\boxed{c_\ell=\sqrt{\frac{T_0}{\mu}}}$$

## Partie III — Modèle de la poutre élancée

### Q14
#### Solution

Des solutions de la forme $y(x,t)=f(x)g(t)$ sont des **ondes stationnaires** (modes propres de la structure). Le modèle s'applique aux poutres élancées ($h\ll L$) en **petits déplacements** ($y\ll h$ et $y\ll b$), pour un matériau homogène à comportement **élastique linéaire** (hypothèse d'Euler-Bernoulli : les sections droites restent planes et perpendiculaires à la ligne moyenne), en l'absence d'amortissement et de pesanteur (négligée ici).

Dans une poutre de longueur finie, les réflexions aux extrémités permettent la superposition de deux ondes de même pulsation et de même amplitude se propageant en sens opposés. Les conditions aux limites sélectionnent les modes propres. On observe un mode isolé si les conditions initiales lui correspondent.

En substituant une onde progressive $e^{i(kx-\omega t)}$ dans l'équation de la poutre, on trouve $\omega^2=IEk^4/(\rho S)$. La dispersion qui en résulte n'empêche pas la formation d'une onde stationnaire par réflexion.

### Q15
#### Solution

En substituant $y=f(x)g(t)$ dans $\rho S\,\partial_t^2 y+IE\,\partial_x^4 y=0$ :

$$\frac{\ddot{g}}{g}=-\frac{IE}{\rho S}\frac{f''''}{f}$$

Les deux membres dépendent respectivement de $t$ et de $x$. Ils sont donc égaux à une constante $\lambda$ là où les quotients sont définis. Les équations $\ddot g=\lambda g$ et $IE f''''=-\rho S\lambda f$ restent valables aux zéros des facteurs, en fixant dans l'équation de départ une valeur où l'autre facteur est non nul.

Pour justifier le signe de $\lambda$, utilisons les appuis simples indiqués avant la Q17. On multiplie l'équation spatiale par $f$ et on intègre deux fois par parties. Les termes de bord $[ff'''-f'f'']_0^L$ sont nuls puisque $f=f''=0$ aux appuis. Ainsi,

$$\lambda\int_0^L f^2\,dx=-\frac{IE}{\rho S}\int_0^L (f'')^2\,dx$$

Pour un mode non nul, le membre de droite est strictement négatif, car une fonction affine nulle aux deux extrémités serait identiquement nulle. On pose donc $\lambda=-\omega^2$ avec $\omega>0$. L'équation temporelle devient

$$\ddot{g}+\omega^2 g=0$$

Sa solution $g(t)=G_1\cos\omega t+G_2\sin\omega t$ est **périodique de pulsation $\omega$**.

L'équation spatiale est $f''''=\beta^4 f$ avec $\beta^4=\rho S\omega^2/(IE)$. Les équations d'ordres 4 et 2 donnent respectivement quatre et deux constantes, soit formellement

$$\boxed{6\ \text{constantes d'intégration}}$$

Une normalisation est arbitraire puisque multiplier $f$ par un facteur non nul et diviser $g$ par le même facteur laisse $y$ inchangé. À pulsation fixée, cela laisse cinq paramètres indépendants avant les conditions aux limites. Les quatre conditions d'appui sélectionnent les pulsations et fixent le profil à un facteur près (Q17). Une fois le profil normalisé, les deux conditions initiales du mode déterminent $G_1$ et $G_2$.

### Q16
#### Solution

L'équation $f''''-\beta^4 f=0$ admet l'équation caractéristique $r^4=\beta^4$, de racines $r=\pm\beta$ et $r=\pm i\beta$.

Pour justifier que l'on obtient toutes les solutions, posons $f_\pm=(f\pm f''/\beta^2)/2$. On vérifie que $f_\pm''=\pm\beta^2 f_\pm$. Ainsi $f_+$ est combinaison de cosinus et sinus hyperboliques et $f_-$ de cosinus et sinus ordinaires. Comme $f=f_++f_-$, on obtient

$$\boxed{f(x)=A\cos(\beta x)+B\sin(\beta x)+C\cosh(\beta x)+D\sinh(\beta x)}$$

avec

$$\boxed{\beta=\left(\frac{\rho S\,\omega^2}{IE}\right)^{1/4}}$$

### Q17
#### Solution

À l'origine, les conditions $f(0)=f''(0)=0$ donnent $A+C=0$ et $-A+C=0$, donc $A=C=0$.

À l'autre extrémité, $f(L)=f''(L)=0$ donne, après division de la seconde équation par $\beta^2$,

$$
\begin{cases}
B\sin(\beta L)+D\sinh(\beta L)=0\\
-B\sin(\beta L)+D\sinh(\beta L)=0
\end{cases}
$$

La somme impose $D=0$ puisque $\sinh(\beta L)>0$. Pour un mode non nul, $B\ne0$, donc $\sin(\beta L)=0$ et $\beta_n L=n\pi$.

La relation $\omega^2=\frac{IE}{\rho S}\beta^4$ donne alors

$$\boxed{\omega_n=\frac{n^2\pi^2}{L^2}\sqrt{\frac{IE}{\rho S}}}$$

pour $n=1,2,3,\ldots$ La déformée modale est $f_n(x)=B\sin(n\pi x/L)$ : le mode $n$ comporte $n$ ventres.

### Q18
#### Solution

Dans le modèle étudié, le déplacement vertical $y(x,t)$ est le même sur toute la largeur à abscisse fixée. Sur la figure 6, les lignes transversales restent parallèles à celles des appuis pour les modes **a, c, e et f**. Les modes b, d, g et h présentent des déplacements différents sur les deux bords.

D'après la Q17, le profil en $\sin(n\pi x/L)$ comporte $n$ ventres et $n-1$ nœuds intérieurs. En suivant un bord longitudinal, on compte donc

- **a** — un seul ventre central, $n=1$.
- **c** — deux ventres séparés par un nœud médian, $n=2$.
- **e** — trois ventres et deux nœuds intérieurs, $n=3$.
- **f** — quatre ventres et trois nœuds intérieurs, $n=4$.

### Q19
#### Solution

Pour appliquer la Q17, on assimile chaque travée à une poutre sur deux appuis simples. Les travées réelles étant solidaires, ce calcul donne des estimations.

Données : $S=bh=4\times1{,}07=4{,}28\ \mathrm{m^2}$ ; flexion verticale, $I=\frac{bh^3}{12}\approx0{,}408\ \mathrm{m^4}$ ; $\rho S\approx1{,}16\times10^4\ \mathrm{kg}\cdot\mathrm{m}^{-1}$, d'où $\sqrt{\frac{IE}{\rho S}}\approx1{,}56\times10^3\ \mathrm{m^2}\cdot\mathrm{s}^{-1}$. Pour une travée $L$ en appui simple :

$$f_n=\frac{\omega_n}{2\pi}$$

soit $f_n=\frac{n^2\pi}{2L^2}\sqrt{\frac{IE}{\rho S}}$.

**Modes verticaux** :

$$
\begin{array}{c|rrrr}
\text{Travée} & f_1\ (\mathrm{Hz}) & f_2\ (\mathrm{Hz}) & f_3\ (\mathrm{Hz}) & f_4\ (\mathrm{Hz})\\
\hline
L_1=70\ \mathrm{m} & 0{,}50 & 2{,}0 & 4{,}5 & 8{,}0\\
L_2=144\ \mathrm{m} & 0{,}12 & 0{,}47 & 1{,}06 & 1{,}89\\
L_3=108\ \mathrm{m} & 0{,}21 & 0{,}84 & 1{,}89 & 3{,}4
\end{array}
$$

**Modes latéraux** (flexion dans le sens de la largeur $b$, inertie $I_{\mathrm{lat}}=\frac{hb^3}{12}\approx5{,}71\ \mathrm{m^4}$, d'où $\sqrt{\frac{E I_{\mathrm{lat}}}{\rho S}}\approx5{,}84\times10^3\ \mathrm{m^2}\cdot\mathrm{s}^{-1}$) :

$$
\begin{array}{c|rr}
\text{Travée} & f_1\ (\mathrm{Hz}) & f_2\ (\mathrm{Hz})\\
\hline
L_1=70\ \mathrm{m} & 1{,}87 & 7{,}5\\
L_2=144\ \mathrm{m} & 0{,}44 & 1{,}77\\
L_3=108\ \mathrm{m} & 0{,}79 & 3{,}1
\end{array}
$$

**En vertical**, la fréquence des pas, proche de 2 Hz (Q8), coïncide presque avec celle du mode $n=2$ de la travée $L_1$. Les modes $n=4$ de $L_2$ et $n=3$ de $L_3$, à 1,89 Hz, peuvent aussi être excités pour une cadence légèrement plus lente.

L'harmonique à 8 Hz peut exciter le quatrième mode de $L_1$. Le spectre vertical ne montre en revanche pas de pic marqué à 1,06 Hz.

**En latéral**, supposons que les pieds droit et gauche exercent des efforts symétriques. L'effort change alors de signe à chaque pas et se répète tous les deux pas. Sa fréquence fondamentale est donc voisine de 1 Hz pour la marche étudiée. Aucun mode latéral calculé ne coïncide exactement avec cette fréquence. Le plus proche est le premier mode de $L_3$ à 0,79 Hz. Une cadence d'environ $2\times0{,}79\simeq1{,}6$ pas par seconde pourrait l'exciter. Les modes à 1,77 et 1,87 Hz exigeraient une composante latérale à ces fréquences, que le spectre vertical ne permet pas d'établir.

**Une résonance est donc possible.** Son amplitude dépend de l'amortissement propre à chaque mode et de la répartition des efforts sur les ventres. Le coefficient de la Q5 caractérise le modèle vertical de la partie I et ne suffit pas à prévoir les 75 mm observés latéralement.

## Bilan

- **Oscillateur en régime libre**. L'équation canonique est $\ddot X+2\xi\omega_0\dot X+\omega_0^2X=0$ avec $\omega_0=\sqrt{k/m}$ et $\xi=\alpha/(2\sqrt{km})$. Le régime est harmonique pour $\xi=0$ et pseudo-périodique pour $0<\xi<1$. Le vent déstabilise l'équilibre si $\beta>\alpha$.
- **Oscillateur forcé**. Pour l'excitation algébrique de la Q3, $H=1/(\omega_0^2-\omega^2+2i\xi\omega_0\omega)$. La résonance d'amplitude existe si $\xi<1/\sqrt2$, à $\omega_r=\omega_0\sqrt{1-2\xi^2}$. Le gain vaut environ $1/(2\xi\omega_0^2)$ pour un faible amortissement.
- **Signaux**. Pour $N$ points sur une durée $T$, la résolution est de l'ordre de $1/T$ et la fréquence de Nyquist vaut $(N-1)/(2T)$. La charge verticale combinée se répète à 2 Hz et le cycle d'un même pied à 1 Hz.
- **Ondes dans les milieux continus** : barre élastique $\partial_t^2X=\frac{E}{\rho}\partial_x^2X$ ; corde $\partial_t^2y=\frac{T_0}{\mu}\partial_x^2y$ (tension uniforme aux petits angles).
- **Poutre d'Euler-Bernoulli** : $\rho S\,\partial_t^2y+IE\,\partial_x^4y=0$, équation dispersive, ondes stationnaires $y=f(x)g(t)$ ; appui simple : $\omega_n=\frac{n^2\pi^2}{L^2}\sqrt{\frac{IE}{\rho S}}$, déformée en $\sin(n\pi x/L)$. Plusieurs modes verticaux sont proches de la cadence des pas. La flexion latérale nécessite une comparaison avec la fréquence du balancement.
