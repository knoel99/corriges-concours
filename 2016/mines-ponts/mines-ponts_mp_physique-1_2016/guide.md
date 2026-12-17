# Mines-Ponts MP — Physique 1 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/d2e3510ecb4468957e5bc3c2053b023a3a68edac#diff-619d74654f82379c6e5d4b3105a48e4877d7aaf57f1e22d2c68cd44f3f7bac37) |

## Présentation du sujet

Épreuve de Physique I du concours commun Mines-Ponts, filière MP, session 2016 (durée 3 h, calculatrice autorisée, énoncé de 7 pages). Le sujet modélise, par raffinements successifs, la passerelle du **Millennium Bridge** de Londres, qui s'est mise à osciller latéralement (amplitude ≈ 75 mm, fréquence de l'ordre du hertz) le jour de son inauguration en 2000, obligeant sa fermeture deux jours plus tard. Les trois parties correspondent à trois niveaux de modélisation :

- **Partie I — Oscillateur simple (Q1–Q9)** : oscillateur masse-ressort-amortisseur soumis au forçage périodique de la marche d'un piéton. Notions mobilisées : équation canonique de l'oscillateur amorti ($\omega_0$, $\xi$), régimes libre (harmonique, pseudo-périodique) et forcé, fonction de transfert complexe, résonance d'amplitude, diagramme de Bode, échantillonnage et analyse spectrale (résolution $\Delta f$, fréquence de Nyquist), amortissement négatif par le vent. On confronte la réponse verticale de l'oscillateur au spectre de la marche.
- **Partie II — Système élastique continu (Q10–Q13)** : on passe du discret au continu. Notions : loi de Hooke, module d'Young et son unité (Pa), équation des ondes longitudinales dans une barre ($c=\sqrt{E/\rho}$), modèle de la corde vibrante (tension uniforme aux petits angles, $c_\ell=\sqrt{T_0/\mu}$).
- **Partie III — Modèle de la poutre élancée (Q14–Q19)** : équation d'Euler-Bernoulli $\rho S\,\partial_t^2 y+IE\,\partial_x^4 y=0$, ondes stationnaires, modes propres d'une poutre en appui simple ($\omega_n\propto n^2$), puis application numérique aux trois travées réelles du pont (70, 144, 108 m) en modes verticaux et latéraux, pour conclure au risque de résonance avec les piétons.

**Difficulté et gestion du temps** : 3 h pour 19 questions, soit environ 9 minutes par question. Les questions de cours directes (Q1–Q4, Q10–Q13, Q15–Q17) rapportent vite : les mener proprement. Q5 et Q8 demandent une lecture de figure (méthode + ordre de grandeur). Q19 est le bilan chiffré de tout le sujet : ne pas la laisser passer. **Questions abordables à ne pas manquer** : Q1–Q4, Q10–Q13, Q15–Q17, Q19 (calcul guidé).

## Partie I — Oscillateur simple

Cette partie enchaîne la mise en équation de l'oscillateur (Q1–Q2), son forçage par la marche d'un piéton (Q3–Q6), puis l'analyse expérimentale du signal de marche (Q7–Q9). **Rappels de cours** : équation canonique $\ddot X+2\xi\omega_0\dot X+\omega_0^2X=0$ ; équation caractéristique $r^2+2\xi\omega_0 r+\omega_0^2=0$, de discriminant $\Delta=4\omega_0^2(\xi^2-1)$.

En régime sinusoïdal forcé, on remplace $\mathrm{d}/\mathrm{d}t$ par $i\omega$ en représentation complexe. La figure 3 donne en dB le gain sans dimension $\omega_0^2|H|$, soit $20\log_{10}(\omega_0^2|H|)$.

### Q1
> [!INDICATION]
> Faire le bilan des actions mécaniques sur la masse (poids, ressort, amortisseur) et appliquer la relation fondamentale de la dynamique projetée sur $\vec{u_x}$ ; on rappelle que la longueur du ressort vaut $\ell=x$.

> [!INDICATION]
> Pour éliminer les termes constants (poids, longueur à vide), poser $X=x-\tilde{x}$ où $\tilde{x}$ est la position d'équilibre, définie par un second membre nul à vitesse nulle.

#### Solution

Bilan des actions sur $m$ : poids $-mg\,\vec{u_x}$, rappel du ressort $-k(\ell-\ell_0)\vec{u_x}$ avec $\ell=x$, frottement $-\alpha\dot{x}\vec{u_x}$. La RFD donne :

$$m\ddot{x}=-k(x-\ell_0)-\alpha\dot{x}-mg$$

Position d'équilibre : $\tilde{x}=\ell_0-\frac{mg}{k}$ (soit $\ell_0-g/\omega_0^2$ avec $\omega_0^2=k/m$). Avec $X=x-\tilde{x}$ :

$$\boxed{\ddot{X}+2\xi\omega_0\dot{X}+\omega_0^2 X=0}$$

$$\boxed{\omega_0=\sqrt{\frac{k}{m}}}$$

$$\boxed{\xi=\frac{\alpha}{2m\omega_0}}$$

$\omega_0$ est la pulsation propre (rad/s), $\xi$ le coefficient d'amortissement réduit (sans dimension) ; $2\xi\omega_0=\alpha/m$, soit $\xi=\alpha/(2\sqrt{km})$.

> [!METHODE]
> Pour un oscillateur avec termes constants (poids, précontrainte) : toujours se ramener à l'écart à la position d'équilibre, qui vérifie l'équation homogène.

### Q2
> [!INDICATION]
> Résoudre l'équation caractéristique de l'équation canonique ; le signe du discriminant réduit $\omega_0^2(\xi^2-1)$ distingue les régimes. Traiter $\xi=0$ puis $0<\xi<1$ avec les conditions initiales $X(0)=X_0$, $\dot X(0)=V_0$.

> [!INDICATION]
> En régime pseudo-périodique, poser $\omega_p=\omega_0\sqrt{1-\xi^2}$ ; les constantes se déterminent sur la forme $X(t)=e^{-\xi\omega_0 t}[A\cos\omega_p t+B\sin\omega_p t]$.

> [!INDICATION]
> Pour le vent : la force $\beta\dot{x}\vec{u_x}$ s'ajoute au second membre. Quel est alors le signe de l'amortissement effectif ? Que se passe-t-il si $\beta$ dépasse $\alpha$ ?

#### Solution

**Cas $\xi=0$** :

$$\boxed{X(t)=X_0\cos\omega_0 t+\frac{V_0}{\omega_0}\sin\omega_0 t}$$

régime harmonique, période $T_0=2\pi/\omega_0$, amplitude constante $\sqrt{X_0^2+V_0^2/\omega_0^2}$.

**Cas $0<\xi<1$**. La pseudo-pulsation vaut $\omega_p=\omega_0\sqrt{1-\xi^2}$.

Les racines de l'équation caractéristique sont $-\xi\omega_0\pm i\omega_p$. La condition sur la position fixe à $X_0$ le coefficient du cosinus. Pour le coefficient $B_p$ du sinus, la condition sur la vitesse donne $V_0=-\xi\omega_0 X_0+\omega_p B_p$.

$$\boxed{X(t)=e^{-\xi\omega_0 t}\left[X_0\cos\omega_p t+\frac{V_0+\xi\omega_0 X_0}{\omega_p}\sin\omega_p t\right]}$$

Le régime est pseudo-périodique, de pseudo-période $T_p=2\pi/\omega_p>T_0$. Les enveloppes sont $\pm R\,e^{-\xi\omega_0 t}$ avec

$$R=\sqrt{X_0^2+\left(\frac{V_0+\xi\omega_0 X_0}{\omega_p}\right)^2}$$

Le décrément logarithmique vaut $\delta=\xi\omega_0 T_p$, soit $\delta=\frac{2\pi\xi}{\sqrt{1-\xi^2}}$.

**Vent** :

$$\ddot{X}+\left(2\xi\omega_0-\frac{\beta}{m}\right)\dot{X}+\omega_0^2 X=0$$

Si $\beta<\alpha$, le mouvement reste amorti. Pour $\beta=\alpha$, le vent compense exactement les pertes.

Si $\beta>\alpha$, l'amortissement effectif devient négatif et **l'équilibre est instable**. Pour $0<\beta-\alpha<2m\omega_0$, les racines sont complexes de partie réelle $(\beta-\alpha)/(2m)>0$. L'amplitude des oscillations croît alors exponentiellement dans le modèle linéaire. Au-delà de ce régime, les racines sont réelles positives et la divergence se fait sans oscillations.

> [!PIEGE]
> Ne pas confondre période propre $T_0=2\pi/\omega_0$ et pseudo-période $T_p=2\pi/\omega_p$ ; ne pas oublier que la condition initiale sur la vitesse décale la phase (terme en $V_0+\xi\omega_0 X_0$).

### Q3
> [!INDICATION]
> La composante statique $F_0$ du poids du piéton ne fait que déplacer l'équilibre : poser $Y=X+F_0/(m\omega_0^2)$ pour ne garder que la partie oscillante.

> [!INDICATION]
> Passer en représentation complexe ($\underline{Y}=Y_m e^{i\omega t}$, excitation $\underline{E}=\underline{F_1}/m$) : remplacer $\mathrm{d}/\mathrm{d}t$ par $i\omega$ et identifier $\underline{Y}/\underline{E}$.

#### Solution

Avec $\vec{F}(t)=-(F_0+F_1\cos\omega t)\vec{u_x}$ :

$$m\ddot{x}=-k(x-\ell_0)-\alpha\dot{x}-mg-F_0-F_1\cos\omega t$$

Avec $Y=X+\frac{F_0}{m\omega_0^2}$ :

$$\boxed{\ddot{Y}+2\xi\omega_0\dot{Y}+\omega_0^2 Y=-\frac{F_1}{m}\cos\omega t}$$

On prend pour excitation la projection sur l'axe ascendant, avec $F_1=0{,}4F_0>0$ et $\omega=2\pi f$.

$$\underline E=\frac{\underline{F_1}}{m}=-\frac{F_1}{m}e^{i\omega t}$$

En complexe, $(\omega_0^2-\omega^2+2i\xi\omega_0\omega)\underline{Y}=\underline{E}$, d'où

$$\boxed{H(\omega)=\frac{\underline{Y}}{\underline{E}}=\frac{1}{\omega_0^2-\omega^2+2i\xi\omega_0\omega}}$$

et, avec $\Omega=\omega/\omega_0$ :

$$\boxed{H=\frac{1/\omega_0^2}{1-\Omega^2+2i\xi\Omega}}$$

Avec la convention opposée $\underline E_+=(F_1/m)e^{i\omega t}$, le rapport $\underline Y/\underline E_+$ vaudrait $-H$. Le module est le même, la phase diffère de $\pi$.

> [!METHODE]
> En sinusoïdal forcé, la fonction de transfert s'obtient mécaniquement en remplaçant $p$ par $i\omega$ dans l'équation écrite avec l'opérateur $p=\mathrm{d}/\mathrm{d}t$.

### Q4
> [!INDICATION]
> Étudier les variations de $|H|^2$ en fonction de $\Omega=\omega/\omega_0$ : le maximum de $|H|$ correspond au minimum du dénominateur $(1-\Omega^2)^2+4\xi^2\Omega^2$.

> [!INDICATION]
> La dérivée du dénominateur ne s'annule en $\Omega_r>0$ que sous une condition sur $\xi$ ; pour le gain à la résonance, faire un développement limité en $\xi^2\ll1$.

#### Solution

$$|H|^2=\frac{1/\omega_0^4}{(1-\Omega^2)^2+4\xi^2\Omega^2}$$

Le dénominateur $D(\Omega)=(1-\Omega^2)^2+4\xi^2\Omega^2$ vérifie

$$D'(\Omega)=4\Omega(\Omega^2+2\xi^2-1)$$

Pour $\Omega>0$, cette dérivée passe du signe négatif au signe positif si et seulement si

$$\boxed{\xi<\frac{1}{\sqrt{2}}}$$

Sinon, le minimum est en $\Omega=0$. Dans le cas résonant, la racine positive de $D'$ donne

$$\boxed{\omega_r=\omega_0\sqrt{1-2\xi^2}}$$

avec le gain

$$|H|(\omega_r)=\frac{1/\omega_0^2}{2\xi\sqrt{1-\xi^2}}$$

soit, quand $\xi^2\ll1$ :

$$\boxed{|H|(\omega_r)\approx\frac{1}{2\xi\omega_0^2}}$$

> [!PIEGE]
> La résonance d'amplitude (max de $|H|$) n'existe que pour $\xi<1/\sqrt2$ ; la résonance de vitesse (max de $\omega|H|$) a toujours lieu en $\omega_0$. Ne pas les confondre.

### Q5
> [!INDICATION]
> Repérer le maximum de la courbe 1 de la figure 3. Quelle approximation de la Q4 relie son abscisse à la pulsation propre ?

> [!INDICATION]
> Identifier la grandeur sans dimension portée en ordonnée et convertir les décibels en gain linéaire avant d'utiliser la Q4.

#### Solution

La figure 3 donne le gain normalisé $20\log_{10}(\omega_0^2|H|)$ en décibels. Le maximum de la courbe 1 se lit à $\omega_r\simeq12{,}2\ \mathrm{rad\,s^{-1}}$, pour un gain de $9\ \mathrm{dB}$.

D'après la Q4, si $\xi^2\ll1$, la pulsation du pic est proche de $\omega_0$ et

$$\frac{1}{2\xi}\simeq10^{9/20}\simeq2{,}8$$

$$\boxed{\xi\simeq0{,}18\ \text{(ordre de grandeur }10^{-1}\text{)}}$$

$$\boxed{\omega_0\simeq\omega_r\simeq12\ \mathrm{rad\,s^{-1}}}$$

En conservant le décalage du pic, $\omega_0=\omega_r/\sqrt{1-2\xi^2}\simeq12{,}6\ \mathrm{rad\,s^{-1}}$, soit $f_0\simeq2\ \mathrm{Hz}$.

> [!PIEGE]
> Valeurs de lecture graphique : donner des ordres de grandeur, pas une précision illusoire.

### Q6
> [!INDICATION]
> Relier la question au résultat de Q4 : que vaut le gain à la résonance quand $\xi$ est faible ? Quelles conséquences pour l'amplitude, la sécurité, le confort ?

#### Solution

À la résonance, l'amplitude vaut $\approx\frac{1}{2\xi}$ fois la réponse quasi statique : avec $\xi$ faible, elle devient très grande. D'où inconfort, panique, fatigue et risque de ruine. Connaître les fréquences de résonance permet de décaler les fréquences propres (masse, raideur, géométrie), d'ajouter de l'amortissement, ou d'interdire les excitations dangereuses.

### Q7
> [!INDICATION]
> Quel capteur mesure la force exercée par le pied ? Quelle grandeur mesurer sur le tablier pour étudier sa réponse à cette force ?

#### Solution

**Plateforme de force à jauges de déformation** (pont de Wheatstone), **capteur piézoélectrique**, **capteur de pression** capacitif sous le revêtement, ou **accéléromètre** sur le tablier. Ce dernier mesure une accélération. Pour remonter à la force, il faut connaître la réponse dynamique du tablier.

### Q8
> [!INDICATION]
> Pour les $N=300$ points, compter les intervalles entre les deux bornes. En déduire $f_e$, puis comparer le pas en fréquence et la fréquence de Nyquist des quatre acquisitions.

> [!INDICATION]
> Partir du spectre qui couvre la bande la plus large. Où se replient ses principales raies si la fréquence d'échantillonnage diminue ?

> [!INDICATION]
> Les fréquences caractéristiques se lisent aussi sur les périodes de la charge combinée et de la charge par pied de la figure 2.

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

> [!METHODE]
> À nombre de points fixé, allonger l'acquisition affine la résolution mais réduit la fréquence de Nyquist. Pour éviter le repliement, il faut échantillonner à plus du double de la fréquence maximale utile et filtrer les composantes plus élevées avant l'échantillonnage.

### Q9
> [!INDICATION]
> Comparer la pulsation de la charge verticale combinée (Q8) à celle du pic de la courbe 1 (Q5).

> [!INDICATION]
> À la pulsation des pas, relever l'écart entre les deux courbes de la figure 3. Quel facteur sur l'amplitude représente cet écart en décibels ?

#### Solution

La marche impose une force verticale de pulsation $2\pi f_{\text{pas}}\simeq12{,}6\ \mathrm{rad\,s^{-1}}$ (Q8), très proche du pic de la courbe 1, à $12{,}2\ \mathrm{rad\,s^{-1}}$ (Q5). **La marche peut donc exciter la résonance verticale du pont**, surtout si de nombreux piétons marchent en phase.

Vers $12\ \mathrm{rad\,s^{-1}}$, le gain passe d'environ 9 dB à 1 dB avec l'amortisseur harmonique. À excitation égale, l'amplitude est divisée par environ $10^{(9-1)/20}\simeq2{,}5$. La courbe 2 présente deux maxima plus faibles, vers 8 et 15 $\mathrm{rad\,s^{-1}}$, de part et d'autre de la zone sollicitée. **L'amortisseur réduit ainsi la réponse à la cadence de marche.**

La partie I néglige la force horizontale. Elle ne permet donc pas d'expliquer quantitativement les oscillations latérales de 75 mm.

#### Compléments de cours — Partie I (oscillateur amorti, forçage, signaux)

**Équation canonique.** $\ddot X+2\xi\omega_0\dot X+\omega_0^2X=0$. Selon $\xi$, le régime est harmonique ($\xi=0$), pseudo-périodique ($0<\xi<1$), critique ($\xi=1$) ou apériodique ($\xi>1$).

En régime pseudo-périodique, la pseudo-pulsation vaut $\omega_p=\omega_0\sqrt{1-\xi^2}$ et l'enveloppe décroît comme $e^{-\xi\omega_0 t}$. Un terme de « frottement négatif » ($\beta>\alpha$) rend le système instable.

**Forçage sinusoïdal.** En complexe, $\underline{Y}=H(\omega)\underline{E}$ avec $H(\omega)=\frac{1}{\omega_0^2-\omega^2+2i\xi\omega_0\omega}$. Résonance d'amplitude si $\xi<1/\sqrt2$, en $\omega_r=\omega_0\sqrt{1-2\xi^2}$.

Pour $\xi^2\ll1$, le gain vaut environ $\frac{1}{2\xi\omega_0^2}$ au maximum et le pic dépasse le plateau basse fréquence d'environ $20\log_{10}\frac{1}{2\xi}$ dB.

**Échantillonnage.** Pour $N$ points sur la durée $T$, $\Delta f=f_e/N\simeq1/T$ et $f_N=f_e/2$. La charge verticale combinée a pour fondamental la fréquence des pas (environ 2 Hz), double de la fréquence du cycle d'un même pied.

## Partie II — Système élastique continu

Cette partie passe du système discret au milieu continu : d'abord la barre en traction-compression (Q10–Q11), puis le modèle de la corde pour le mouvement transverse (Q12–Q13). **Rappels de cours** : loi de Hooke $F=ES\,\Delta L/L$ (E en Pa = N/m²) ; équation de d'Alembert $\partial_t^2 u=c^2\partial_x^2 u$ ; aux petits angles, $\sin\alpha\approx\tan\alpha=\partial y/\partial x$ et $d\ell\approx dx$.

### Q10
> [!INDICATION]
> Repartir de la loi de Hooke $F=ES\,\Delta L/L$ et faire une analyse dimensionnelle de $E=FL/(S\,\Delta L)$.

#### Solution

Le rapport $\Delta L/L$ est sans dimension. D'après la loi de Hooke, $E=(F/S)/(\Delta L/L)$ a donc la dimension d'une pression. Son unité SI est le pascal.

$$\boxed{[E]=\mathrm{Pa}}$$

### Q11
> [!INDICATION]
> Comparer les déplacements des deux extrémités de la tranche $[x,x+dx]$ et développer leur différence au premier ordre en $dx$.

> [!INDICATION]
> La force de traction exercée par la partie droite sur la partie gauche s'obtient par la loi de Hooke. Appliquer ensuite le principe fondamental de la dynamique (PFD) à la tranche de masse $\rho S\,dx$.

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

Force de traction (partie droite sur partie gauche) :

$$\vec{F}(x,t)=ES\frac{\partial X}{\partial x}\vec{u_x}$$

PFD sur la tranche :

$$\rho S\,dx\,\frac{\partial^2 X}{\partial t^2}=F(x+dx,t)-F(x,t)$$

Au premier ordre en $dx$, le développement de $F(x+dx,t)$ autour de $x$ donne

$$\rho S\,dx\,\frac{\partial^2 X}{\partial t^2}=\frac{\partial F}{\partial x}\,dx$$

d'où

$$\boxed{\frac{\partial^2 X}{\partial t^2}=\frac{E}{\rho}\frac{\partial^2 X}{\partial x^2}}$$

équation de d'Alembert, célérité $c=\sqrt{E/\rho}$.

> [!METHODE]
> Sur une tranche, la résultante des efforts aux deux extrémités fait apparaître la dérivée spatiale de la force. Ici, la loi de Hooke relie cette force à la dérivée du déplacement, ce qui explique la dérivée seconde en espace.

### Q12
> [!INDICATION]
> Appliquer le PFD au tronçon de corde en projection horizontale : les déplacements étant verticaux, l'accélération horizontale est nulle. Que devient $T\cos\alpha$ ?

> [!INDICATION]
> Conclure avec l'hypothèse des petits angles ($\cos\alpha\approx1$).

#### Solution

Projection horizontale du PFD sur le tronçon de masse $\mu\,d\ell$ :

$$T(x+dx)\cos\alpha(x+dx)-T(x)\cos\alpha(x)=0$$

$T\cos\alpha$ est indépendant de $x$ ; aux petits angles $\cos\alpha\approx1$, donc :

$$\boxed{T(x,t)=T_0\quad\text{indépendant de }x}$$

### Q13
> [!INDICATION]
> Projection verticale du PFD sur le même tronçon, avec $T=T_0$ : linéariser $\sin\alpha\approx\tan\alpha=\partial y/\partial x$ et $d\ell\approx dx$.

#### Solution

$$\mu\,d\ell\,\frac{\partial^2 y}{\partial t^2}=T_0\left[\sin\alpha(x+dx)-\sin\alpha(x)\right]$$

Au premier ordre en pente, $d\ell\simeq dx$ et $\sin\alpha\simeq\partial_x y$. La différence des pentes aux extrémités vaut $\partial_x^2 y\,dx$ au premier ordre en $dx$. Après division par $dx$, il vient

$$\mu\frac{\partial^2 y}{\partial t^2}=T_0\frac{\partial^2 y}{\partial x^2}$$

d'où

$$\boxed{\frac{\partial^2 y}{\partial t^2}=c_\ell^2\frac{\partial^2 y}{\partial x^2}}$$

avec

$$\boxed{c_\ell=\sqrt{\frac{T_0}{\mu}}}$$

#### Compléments de cours — Partie II (ondes élastiques)

**Barre en traction-compression.** $\partial_t^2 X=\frac{E}{\rho}\partial_x^2 X$ : ondes longitudinales de célérité $c=\sqrt{E/\rho}$. La déformation locale est $\varepsilon=\partial X/\partial x$ et la contrainte $\sigma=E\varepsilon$ (loi de Hooke locale), la force de traction $F=S\sigma$.

**Corde vibrante.** Aux petits angles, la tension est uniforme ($T=T_0$) et $\partial_t^2 y=\frac{T_0}{\mu}\partial_x^2 y$ : ondes transversales de célérité $c_\ell=\sqrt{T_0/\mu}$. Dans l'équation de la partie III, le rappel est assuré par la rigidité de flexion de la poutre.

## Partie III — Modèle de la poutre élancée

Cette partie écrit l'équation d'Euler-Bernoulli (donnée), la résout par séparation des variables (Q14–Q16), applique les conditions d'appui simple (Q17), identifie des modes sur une figure (Q18) et conclut par le calcul numérique des fréquences propres du Millennium Bridge (Q19).

**Rappels de cours**. Dans l'équation $\rho S\,\partial_t^2 y+IE\,\partial_x^4 y=0$, la séparation des variables permet d'isoler une fonction du temps et une fonction de l'espace. En appui simple, le déplacement $y$ et la courbure $\partial_x^2 y$ s'annulent aux extrémités.

### Q14
> [!INDICATION]
> Dans une solution $y(x,t)=f(x)g(t)$, les zéros de $f$ se déplacent-ils au cours du temps ?

> [!INDICATION]
> Quel rôle jouent les réflexions aux extrémités d'une poutre de longueur finie ?

#### Solution

Ce sont des **ondes stationnaires** (modes propres). Hypothèses : poutre élancée ($h\ll L$), petits déplacements ($y\ll h,b$), matériau homogène élastique linéaire (Euler-Bernoulli), sans amortissement ni pesanteur.

Dans une poutre de longueur finie, les réflexions aux extrémités permettent la superposition de deux ondes de même pulsation et de même amplitude se propageant en sens opposés. Les conditions aux limites sélectionnent les modes propres. On observe un mode isolé si les conditions initiales lui correspondent.

### Q15
> [!INDICATION]
> Substituer $y=f(x)g(t)$ dans l'équation et séparer les variables. Quel signe doit avoir la constante de séparation pour un mouvement vibratoire borné ?

> [!INDICATION]
> Pour vérifier ce signe, anticiper les conditions d'appui de la Q17 et intégrer deux fois par parties le produit de $f$ par sa dérivée quatrième. Pour le décompte, examiner l'ordre des équations et la normalisation du produit $fg$.

#### Solution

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
> [!INDICATION]
> Résoudre l'équation caractéristique de $f''''-\beta^4 f=0$ : quelles sont ses quatre racines ? Écrire la solution générale réelle.

> [!INDICATION]
> Relier $\beta$ à $\omega$ par la constante de séparation de Q15.

#### Solution

L'équation $f''''-\beta^4 f=0$ admet l'équation caractéristique $r^4=\beta^4$, de racines $r=\pm\beta$ et $r=\pm i\beta$.

Pour justifier que l'on obtient toutes les solutions, posons $f_\pm=(f\pm f''/\beta^2)/2$. On vérifie que $f_\pm''=\pm\beta^2 f_\pm$. Ainsi $f_+$ est combinaison de cosinus et sinus hyperboliques et $f_-$ de cosinus et sinus ordinaires. Comme $f=f_++f_-$, on obtient

$$\boxed{f(x)=A\cos(\beta x)+B\sin(\beta x)+C\cosh(\beta x)+D\sinh(\beta x)}$$

$$\boxed{\beta=\left(\frac{\rho S\,\omega^2}{IE}\right)^{1/4}}$$

### Q17
> [!INDICATION]
> Appliquer les quatre conditions aux limites $f(0)=f(L)=0$, $f''(0)=f''(L)=0$ à la solution générale de Q16 : quelles constantes s'annulent, quelle condition reste-t-il sur $\beta L$ ?

> [!INDICATION]
> Exprimer $\omega$ en fonction de $\beta$ (Q15) pour obtenir les pulsations propres $\omega_n$.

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

pour $n=1,2,3,\ldots$, avec la déformée $f_n(x)=B\sin(n\pi x/L)$ ($n$ ventres).

> [!METHODE]
> Poutre en appui simple : seuls les sinus survivent, et la quantification $\beta_n=n\pi/L$ vient de l'annulation en $x=L$ ; remarquer que $\omega_n\propto n^2$ (et non $n$), caractéristique de la flexion.

### Q18
> [!INDICATION]
> Les nœuds aux extrémités suffisent-ils pour choisir les modes ? Examiner le déplacement des deux bords du tablier à une même abscisse.

> [!INDICATION]
> Pour chaque mode retenu, compter les ventres (maxima de $|y|$) : le nombre de ventres est l'entier $n$ du mode.

#### Solution

Dans le modèle étudié, le déplacement vertical $y(x,t)$ est le même sur toute la largeur à abscisse fixée. Sur la figure 6, les lignes transversales restent parallèles à celles des appuis pour les modes **a, c, e et f**. Les modes b, d, g et h présentent des déplacements différents sur les deux bords.

D'après la Q17, le profil en $\sin(n\pi x/L)$ comporte $n$ ventres et $n-1$ nœuds intérieurs. En suivant un bord longitudinal, on compte donc

- **a** — un seul ventre central, $n=1$.
- **c** — deux ventres séparés par un nœud médian, $n=2$.
- **e** — trois ventres et deux nœuds intérieurs, $n=3$.
- **f** — quatre ventres et trois nœuds intérieurs, $n=4$.

### Q19
> [!INDICATION]
> Calculer $S$, $I=bh^3/12$ (flexion verticale), $\rho S$ et $\sqrt{IE/(\rho S)}$ ; appliquer la formule de Q17 à chaque travée $L_1,L_2,L_3$ : $f_n=\frac{n^2\pi}{2L^2}\sqrt{IE/(\rho S)}$.

> [!INDICATION]
> Refaire le calcul en flexion latérale en échangeant les rôles de $b$ et $h$. Combien de pas faut-il pour que l'effort latéral retrouve son sens initial ?

#### Solution

Pour appliquer la Q17, on assimile chaque travée à une poutre sur deux appuis simples. Les travées réelles étant solidaires, ce calcul donne des estimations. Pour la flexion verticale, $S=bh$ et $I=bh^3/12$. La Q17 donne la fréquence en hertz

$$f_n=\frac{n^2\pi}{2L^2}\sqrt{\frac{IE}{\rho S}}$$

On obtient $S=4{,}28\ \mathrm{m^2}$, $I\approx0{,}408\ \mathrm{m^4}$, $\rho S\approx1{,}16\times10^4\ \mathrm{kg}\cdot\mathrm{m}^{-1}$, $\sqrt{IE/(\rho S)}\approx1{,}56\times10^3\ \mathrm{m^2}\cdot\mathrm{s}^{-1}$.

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

**Modes latéraux** ($I_{\mathrm{lat}}=\frac{hb^3}{12}\approx5{,}71\ \mathrm{m^4}$, $\sqrt{E I_{\mathrm{lat}}/(\rho S)}\approx5{,}84\times10^3\ \mathrm{m^2}\cdot\mathrm{s}^{-1}$) :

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

> [!PIEGE]
> En mode latéral, le moment quadratique devient $hb^3/12$. Comparer chaque fréquence propre à celle de la composante de force qui agit dans la même direction.

#### Compléments de cours — Partie III (poutre d'Euler-Bernoulli)

**Équation et dispersion.** $\rho S\,\partial_t^2 y+IE\,\partial_x^4 y=0$. Pour une onde progressive $y\propto e^{i(kx-\omega t)}$, on obtient $\omega^2=\frac{IE}{\rho S}k^4$, donc $\omega=\sqrt{\frac{IE}{\rho S}}k^2$. La poutre est un milieu dispersif (la célérité de phase $c_\varphi=\omega/k$ dépend de $k$).

**Modes propres en appui simple.** $f_n(x)=B\sin(n\pi x/L)$, $\omega_n=\frac{n^2\pi^2}{L^2}\sqrt{\frac{IE}{\rho S}}$ : les fréquences propres croissent en $n^2$. Conditions aux limites de l'appui simple : déplacement nul et moment nul ($y''=0$) à chaque extrémité.

**Application numérique.** Pour chaque travée $L$, $f_n=\frac{n^2\pi}{2L^2}\sqrt{\frac{IE}{\rho S}}$. Comparer le résultat à la fréquence des pas en vertical et à celle du cycle en latéral. Changer d'inertie ($bh^3/12$ vertical, $hb^3/12$ latéral) change les fréquences d'un facteur $\sqrt{b^2/h^2}=b/h\approx3{,}7$.

## Bilan

**Méthodes à retenir** :

- Oscillateur amorti : se ramener à l'écart à l'équilibre ; équation canonique, $\omega_0=\sqrt{k/m}$, $\xi=\alpha/(2\sqrt{km})$ ; régimes selon $\xi$.
- En régime forcé, $H(\omega)=1/(\omega_0^2-\omega^2+2i\xi\omega_0\omega)$ obtenu en remplaçant $\mathrm{d}/\mathrm{d}t$ par $i\omega$ ; résonance d'amplitude si $\xi<1/\sqrt2$ (Q1–Q4).
- Lecture de Bode (Q5). L'abscisse du pic est $\omega_r$. Pour $\xi^2\ll1$, elle est proche de $\omega_0$ et le pic dépasse le plateau d'environ $20\log_{10}(1/(2\xi))$ dB.
- Signaux (Q8). Avec $\Delta f\simeq1/T$ et $f_N=(N-1)/(2T)$, vérifier la bande accessible avant d'interpréter les pics. La charge combinée a pour fondamental la fréquence des pas, voisine de 2 Hz.
- Milieux continus : PFD sur une tranche + développement de Taylor à l'ordre 1 → équation d'onde ; barre : $c=\sqrt{E/\rho}$ ; corde : $T$ uniforme aux petits angles, $c_\ell=\sqrt{T_0/\mu}$ (Q10–Q13).
- Poutre d'Euler-Bernoulli : séparation des variables → ondes stationnaires ; appui simple → $\omega_n=\frac{n^2\pi^2}{L^2}\sqrt{IE/(\rho S)}$, déformée en sinus, $n$ ventres (Q14–Q18) ; comparaison des fréquences propres aux fréquences d'excitation pour conclure au risque de résonance (Q19).

**Pré-requis à revoir** : équation caractéristique et régimes de l'oscillateur du 2nd ordre, représentation complexe en sinusoïdal forcé, diagramme de Bode, théorème de Shannon (Nyquist), loi de Hooke et analyse dimensionnelle, équations aux dérivées partielles des ondes (corde, barre), séparation des variables et conditions aux limites d'appui simple.

**Questions classiques transposables** : Q2 (régimes de l'oscillateur, amortissement négatif), Q3–Q4 (fonction de transfert et résonance du 2nd ordre), Q5 (lecture de Bode), Q8 (résolution/Nyquist), Q11–Q13 (passage discret → continu), Q17 (modes propres d'une poutre), Q19 (résonance d'une structure réelle avec un forçage humain).
