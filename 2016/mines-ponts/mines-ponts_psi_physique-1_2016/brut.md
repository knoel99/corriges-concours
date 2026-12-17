# Mines-Ponts PSI — Physique 1 2016 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L'épreuve, d'une durée de 3 heures avec calculatrice autorisée, étudie les vibrations du Millennium Bridge. Les questions 1 à 9 confrontent la réponse d'un oscillateur amorti au forçage par la marche. Les questions 10 à 13 établissent les équations des petites déformations d'une barre et d'une corde. Les questions 14 à 19 portent sur les modes de flexion d'une poutre et leur possible excitation par des piétons.

## Partie I — Oscillateur simple

### Q1
#### Solution

L'axe est orienté vers le haut et la longueur du ressort est $x$. La projection de la relation fondamentale de la dynamique donne

$$m\ddot x=-mg-k(x-\ell_0)-\alpha\dot x.$$

À l'équilibre, le ressort est comprimé de $mg/k$. En posant $\omega_0=\sqrt{k/m}$, on obtient

$$\boxed{\tilde x=\ell_0-\frac{g}{\omega_0^2}}$$

Le changement de variable $X=x-\tilde x$ élimine les termes constants :

$$\boxed{\ddot X+2\xi\omega_0\dot X+\omega_0^2X=0}$$

$\omega_0$ est la **pulsation propre non amortie**, en $\mathrm{rad\,s^{-1}}$. Le **taux d'amortissement** $\xi$, sans dimension, est le rapport de la viscosité à sa valeur critique :

$$\boxed{\xi=\frac{\alpha}{2\sqrt{km}}}$$

### Q2
#### Solution

Pour $\xi=0$, la solution satisfaisant les deux conditions initiales est

$$\boxed{X(t)=X_0\cos(\omega_0t)+\frac{V_0}{\omega_0}\sin(\omega_0t)}$$

Le mouvement est périodique, de période $2\pi/\omega_0$ et d'amplitude constante.

Pour $0<\xi<1$, on pose $\omega_d=\omega_0\sqrt{1-\xi^2}$. Les racines de l'équation caractéristique sont $-\xi\omega_0\pm i\omega_d$. Les conditions initiales donnent

$$\boxed{X(t)=e^{-\xi\omega_0t}\left[X_0\cos(\omega_dt)+\frac{V_0+\xi\omega_0X_0}{\omega_d}\sin(\omega_dt)\right]}$$

Le mouvement est pseudo-périodique, de pseudo-période $2\pi/\omega_d$ ; son enveloppe décroît exponentiellement.

Avec le vent, le coefficient de $\dot X$ dans l'équation en forces devient $\alpha-\beta$. La dérivée de l'énergie mécanique de vibration vaut $(\beta-\alpha)\dot X^2$. **Si $\beta<\alpha$, la vibration reste amortie ; si $\beta=\alpha$, elle ne s'amortit plus ; si $\beta>\alpha$, l'équilibre devient instable** : le vent fournit plus d'énergie que l'amortisseur n'en dissipe.

### Q3
#### Solution

Avec $F_1=\|\vec F_1\|=0{,}4F_0$ et $\omega=2\pi f$, la force projetée vaut $-F_0-F_1\cos(\omega t)$. Poser $Y=X+F_0/k$ revient à mesurer le déplacement depuis l'équilibre sous charge statique. Ainsi,

$$\boxed{\ddot Y+2\xi\omega_0\dot Y+\omega_0^2Y=-\frac{F_1}{m}\cos(\omega t)}$$

Prenons pour entrée l'accélération excitatrice **algébrique**, de représentation complexe $\underline E=-(F_1/m)e^{i\omega t}$. En régime sinusoïdal établi, la dérivation temporelle se traduit par la multiplication par $i\omega$. Avec $\Omega=\omega/\omega_0$, il vient

$$\boxed{\underline H(\omega)=\frac{\underline Y}{\underline E}=\frac{1}{\omega_0^2(1-\Omega^2+2i\xi\Omega)}}$$

Si l'entrée est définie par le **module** de la force dirigée vers le bas, soit $\underline E=(F_1/m)e^{i\omega t}$, le transfert vers le déplacement orienté vers le haut est l'opposé du précédent. Son module, en $\mathrm{s^2}$, est inchangé.

### Q4
#### Solution

Maximiser $|H|$ revient à minimiser, pour $s=\Omega^2\geq 0$, le polynôme

$$D(s)=(1-s)^2+4\xi^2s.$$

Son minimum est atteint à $s=1-2\xi^2$ si cette valeur est positive. Il existe donc un **pic de déplacement à pulsation non nulle** pour

$$\boxed{0<\xi<\frac{1}{\sqrt 2}}$$

Sa pulsation et son gain sont

$$\boxed{\omega_r=\omega_0\sqrt{1-2\xi^2}}$$

$$\boxed{|H(\omega_r)|=\frac{1}{2\xi\omega_0^2\sqrt{1-\xi^2}}\simeq\frac{1}{2\xi\omega_0^2}\quad(\xi^2\ll1)}$$

Pour $\xi\geq 1/\sqrt 2$, le maximum est statique. Pour $\xi=0$, la résonance idéale à $\omega_0$ ne donne pas de régime sinusoïdal établi d'amplitude finie.

### Q5
#### Solution

Sur la courbe 1, l'abscisse du sommet donne $\omega_r\simeq\omega_0$. Soit $\Delta G$ la hauteur du pic en décibels **par rapport au gain statique**. Puisque $|H(0)|=1/\omega_0^2$, on a, à faible amortissement,

$$\Delta G=20\log_{10}\frac{|H(\omega_r)|}{|H(0)|}\simeq20\log_{10}\frac{1}{2\xi}.$$

D'où les relations de lecture :

$$\boxed{\omega_0\simeq\omega_{\rm pic}}$$

$$\boxed{\xi\simeq\frac12\,10^{-\Delta G/20}}$$

Si le gain représenté est normalisé par le gain statique, $\Delta G$ est directement l'ordonnée du sommet en dB. **L'extraction conserve les graduations, mais pas le tracé de la courbe 1** : ni l'abscisse ni la hauteur du pic ne sont lisibles. L'observation de mouvements de l'ordre du hertz donne une échelle de pulsation de plusieurs $\mathrm{rad\,s^{-1}}$, non une mesure de $\omega_0$ ou de $\xi$.

### Q6
#### Solution

Une composante du forçage proche d'une fréquence propre peu amortie peut produire un déplacement très supérieur au déplacement quasi statique dû à la même amplitude de force. **Comparer les fréquences de résonance au spectre des charges** permet de prévenir un inconfort, des contraintes excessives ou de la fatigue, et de choisir les modes à amortir.

### Q7
#### Solution

On peut mesurer la réaction verticale du sol avec une **plateforme de force à jauges de déformation** : la charge déforme un élément élastique et fait varier la tension de sortie d'un pont de jauges étalonné. La somme des charges des deux pieds donne la charge combinée. Un **capteur piézoélectrique** convient également pour la partie variable de l'effort, mais pas pour mesurer durablement le poids statique.

### Q8
#### Solution

Avec $T=t_{\max}-t_{\min}$ et $N$ échantillons, extrémités comprises, la fréquence d'échantillonnage est $f_e=(N-1)/T$. La bande de fréquences positives sans ambiguïté s'arrête à $f_e/2$, sous réserve d'absence de composantes repliées. Le pas de la transformée de Fourier discrète est $\delta f=f_e/N\simeq1/T$.

| Spectre | $T$ (s) | $f_e$ (Hz) | $f_e/2$ (Hz) | $\delta f$ (Hz) |
|---|---:|---:|---:|---:|
| 1 | 179 | 1,67 | 0,835 | 0,0056 |
| 2 | 26 | 11,5 | 5,75 | 0,038 |
| 3 | 89 | 3,36 | 1,68 | 0,011 |
| 4 | 9 | 33,2 | 16,6 | 0,111 |

Pour une cadence de l'ordre de deux pas par seconde, **les spectres 1 et 3 ne permettent pas une identification fiable de la charge** : une composante à $2\,\mathrm{Hz}$ s'y replie, malgré la finesse du pas fréquentiel. Le **spectre 4** est le plus sûr pour rechercher des harmoniques sur une large bande. Le **spectre 2** est le meilleur compromis pour préciser la cadence et ses premières harmoniques, si les composantes au-delà de $5{,}75\,\mathrm{Hz}$ sont négligeables ou filtrées avant échantillonnage.

La charge verticale a une moyenne non nulle : on attend une composante à **fréquence nulle**. Si les deux pieds chargent le sol de manière identique, la charge combinée se répète à chaque pas, à la fréquence $f_{\rm pas}=1/T_{\rm pas}$, d'ordre hertz. Une forme périodique non sinusoïdale admet des harmoniques à $p f_{\rm pas}$, avec $p$ entier positif. Le retour du **même** pied a lieu à $f_{\rm pas}/2$ ; une dissymétrie des appuis peut faire apparaître cette fréquence. La durée finie et les variations de cadence peuvent élargir les pics. **Les raies de la figure 4 ne sont pas visibles dans l'extrait** : une cadence voisine de $2\,\mathrm{Hz}$ est ici un ordre de grandeur de marche, pas une lecture spectrale.

### Q9
#### Solution

La marche produit une composante variable importante, d'amplitude $0{,}4F_0$ dans le modèle. Au voisinage de la résonance peu amortie, l'amplitude de déplacement due à un piéton serait

$$|Y_m|\simeq\frac{0{,}4F_0}{2\xi k}.$$

La cadence des pas, et celle du balancement d'un pied sur l'autre, fournissent des sollicitations à l'échelle du hertz, comme les oscillations observées. En forte affluence, des efforts qui se mettent en phase peuvent s'additionner ; l'adaptation de la marche au mouvement du tablier peut renforcer le balancement latéral. **La proximité fréquentielle et le faible amortissement expliquent la possibilité de grandes amplitudes.** Le modèle vertical seul ne calcule pas les $75\,\mathrm{mm}$ de mouvement latéral rapportés.

Un amortisseur harmonique comporte une masse auxiliaire reliée au tablier par un ressort et un amortisseur. Accordée près du mode gênant, elle exerce une réaction qui réduit le déplacement du tablier dans cette bande ; le mouvement relatif dissipe de l'énergie. C'est la diminution du gain **à la pulsation de sollicitation** qu'il faut vérifier en passant de la courbe 1 à la courbe 2. Leur écart numérique n'est pas lisible dans l'extrait.

## Partie II — Système élastique continu

### Q10
#### Solution

Dans la loi de Hooke, $E$ est le rapport de la contrainte $F/S$ à l'allongement relatif $\Delta L/L$, sans dimension. Il a donc l'unité d'une pression : **le pascal ($\mathrm{Pa}$)**.

### Q11
#### Solution

Les extrémités de la tranche sont, après déformation, en $x+X(x,t)$ et $x+dx+X(x+dx,t)$. Leur distance est $(1+\partial_xX)\,dx$ au premier ordre en $dx$. La déformation relative est donc $\partial_xX$. La loi de Hooke donne l'effort de la droite sur la gauche :

$$\boxed{\vec F(x,t)=ES\,\partial_xX(x,t)\,\hat u_x}$$

La tranche reçoit $-\vec F(x,t)$ à gauche et $\vec F(x+dx,t)$ à droite. Sa masse est $\rho S\,dx$, d'où

$$\rho S\,dx\,\partial_t^2X=F(x+dx,t)-F(x,t).$$

En divisant par $dx$ et en passant à la limite, on obtient l'équation des ondes longitudinales :

$$\boxed{\partial_t^2X=\frac{E}{\rho}\,\partial_x^2X}$$

### Q12
#### Solution

La masse du tronçon est $\mu\,d\ell$, avec $d\ell=\sqrt{1+(\partial_xy)^2}\,dx\simeq dx$. Le mouvement étant vertical, la résultante horizontale des deux tensions est nulle :

$$[T\cos\alpha](x+dx,t)-[T\cos\alpha](x,t)=0.$$

Ainsi $\partial_x(T\cos\alpha)=0$. Comme $\cos\alpha=1$ au premier ordre en pente, **la tension est uniforme en $x$ à cet ordre**. On la note $T_0$ ; une prétension constante imposée aux extrémités la fixe aussi dans le temps.

### Q13
#### Solution

La projection verticale donne

$$\mu\,dx\,\partial_t^2y=\partial_x(T\sin\alpha)\,dx.$$

Avec $T=T_0$ et $\sin\alpha\simeq\partial_xy$, on obtient

$$\boxed{\partial_t^2y=c_\ell^2\,\partial_x^2y}$$

$$\boxed{c_\ell=\sqrt{\frac{T_0}{\mu}}}$$

## Partie III — Modèle de la poutre élancée

### Q14
#### Solution

Une solution réelle de la forme $f(x)g(t)$ représente une **onde stationnaire** : le profil spatial est fixe à un facteur d'amplitude près, et les nœuds ne se déplacent pas. De tels modes apparaissent pour de petites vibrations linéaires d'une poutre finie, avec des appuis fixes réfléchissant les ondes et un amortissement négligeable dans le modèle libre. Le mouvement général peut superposer plusieurs modes.

### Q15
#### Solution

La substitution du produit dans l'équation donne, là où $fg\ne0$,

$$\frac{g''}{g}=-\frac{EI}{\rho S}\frac{f^{(4)}}{f}.$$

Les deux membres dépendent de variables différentes et sont donc constants. Pour un mode de flexion libre stable, on note la constante $-\omega^2$. En effet, pour les appuis simples étudiés ensuite, deux intégrations par parties donnent $\int_0^L f f^{(4)}\,dx=\int_0^L(f'')^2\,dx>0$ pour un mode non nul. Ainsi,

$$\boxed{g''+\omega^2g=0}$$

$$\boxed{f^{(4)}-\frac{\rho S\omega^2}{EI}f=0}$$

On a $g(t)=P\cos(\omega t)+Q\sin(\omega t)$, périodique de pulsation $\omega$. **Les deux équations fournissent six constantes d'intégration**, quatre spatiales et deux temporelles, à $\omega$ fixée. Une normalisation de $f$ est arbitraire puisque seul le produit $fg$ intervient. Après sélection d'un mode par les appuis et normalisation de son profil, il reste deux constantes temporelles.

### Q16
#### Solution

Posons

$$\boxed{\beta=\left(\frac{\rho S\omega^2}{EI}\right)^{1/4}}$$

L'équation caractéristique de l'équation spatiale est $r^4=\beta^4$. Pour $\omega>0$, ses quatre racines distinctes sont $\beta,-\beta,i\beta,-i\beta$. En combinant les exponentielles en fonctions réelles, on obtient

$$\boxed{f(x)=A\cos(\beta x)+B\sin(\beta x)+C\cosh(\beta x)+D\sinh(\beta x)}$$

### Q17
#### Solution

À gauche, $f(0)=f''(0)=0$ impose $A+C=0$ et $-A+C=0$, donc $A=C=0$. À droite, il reste

$$B\sin(\beta L)+D\sinh(\beta L)=0,$$

$$-B\sin(\beta L)+D\sinh(\beta L)=0.$$

La somme impose $D=0$ puisque $\beta L>0$. Pour que $B\ne0$, il faut $\beta L=n\pi$, avec $n=1,2,\ldots$. Les pulsations propres et les profils associés sont

$$\boxed{\omega_n=\left(\frac{n\pi}{L}\right)^2\sqrt{\frac{EI}{\rho S}}}$$

$$\boxed{f_n(x)\ \propto\ \sin\left(\frac{n\pi x}{L}\right)}$$

### Q18
#### Solution

On retient uniquement les **modes de flexion verticale** : les deux bords de la passerelle à une même abscisse se déplacent ensemble verticalement, sans torsion ni flexion latérale. Les extrémités sont des nœuds. Entre elles, les zéros de $f_n$ sont aux abscisses $jL/n$ pour $j=1,\ldots,n-1$. Ainsi,

$$\boxed{n=\text{nombre de ventres longitudinaux}=1+\text{nombre de nœuds intérieurs}}$$

Un seul ventre donne $n=1$, deux ventres de sens opposés donnent $n=2$, etc. **Seuls les libellés « Mode a » à « Mode h » subsistent dans l'extraction de la figure 6** ; l'attribution des lettres ne peut pas en être déduite.

### Q19
#### Solution

Estimons d'abord les fréquences en modélisant **chaque travée** par une poutre sur deux appuis simples. Pour la flexion verticale, $S=bh$ et $I_z=bh^3/12$. Pour la flexion latérale, le moment quadratique pertinent est $I_y=hb^3/12$. En divisant les pulsations de Q17 par $2\pi$, on trouve

$$\boxed{f_{n,\mathrm v}=\frac{\pi n^2 h}{2L^2}\sqrt{\frac{E}{12\rho}}}$$

$$\boxed{f_{n,\mathrm{lat}}=\frac{b}{h}\,f_{n,\mathrm v}}$$

| Travée | $f_{1,\mathrm v}$ (Hz) | Mode vertical proche de deux pas par seconde | $f_{1,\mathrm{lat}}$ (Hz) |
|---|---:|---|---:|
| $L_1=70\,\mathrm m$ | 0,501 | $n=2$ : $2{,}00\,\mathrm{Hz}$ | 1,87 |
| $L_2=144\,\mathrm m$ | 0,118 | $n=4$ : $1{,}89\,\mathrm{Hz}$ | 0,442 |
| $L_3=108\,\mathrm m$ | 0,210 | $n=3$ : $1{,}89\,\mathrm{Hz}$ | 0,786 |

**Oui, plusieurs modes de flexion verticale peuvent être excités par une cadence de marche usuelle.** Il faut que la force ait une composante à la fréquence du mode, dans sa bande de résonance, et qu'elle agisse sur le mode, pas uniquement à ses nœuds.

Latéralement, l'effort change de sens entre pied droit et pied gauche : pour une marche symétrique, sa période est celle de **deux pas**. Le fondamental latéral de la travée de $108\,\mathrm m$, vers $0{,}79\,\mathrm{Hz}$, pourrait ainsi être excité pour une cadence voisine de $1{,}57$ pas par seconde. Il existe également des modes latéraux vers $1{,}77\,\mathrm{Hz}$ (deuxième travée, $n=2$) et $1{,}87\,\mathrm{Hz}$ (première travée, $n=1$) ; ils nécessiteraient une composante **latérale** à ces fréquences. Le spectre vertical ne suffit pas à l'établir.

Ces valeurs sont des estimations, non les fréquences exactes des trois travées **solidaires**, dont les rotations et les moments de flexion se raccordent aux appuis intermédiaires. Appliquer Q17 avec $L=322\,\mathrm m$ seulement décrirait une autre structure, dépourvue de ces deux appuis intermédiaires.

## Bilan

L'oscillateur explique comment un faible amortissement amplifie une charge périodique ; l'échantillonnage détermine quelles composantes de cette charge sont identifiables. Le modèle de poutre précise quels modes peuvent y répondre : sur deux appuis simples, les fréquences de flexion varient comme $n^2/L^2$ et dépendent de la direction de flexion. La compatibilité des fréquences indique un risque de résonance, sans déterminer à elle seule l'amplitude réelle.
