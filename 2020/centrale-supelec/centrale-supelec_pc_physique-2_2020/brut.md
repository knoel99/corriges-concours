# Centrale-Supélec PC — Physique 2 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

**Du neuf dans les sillages** — Épreuve de 4 heures, calculatrice autorisée. La partie I exploite des observations de sillages et les caractéristiques d'un satellite. La partie II établit la dispersion des ondes de gravité à partir des équations du fluide. La partie III compare le cône de Mach au sillage de Kelvin et distingue la limite géométrique du sillage de la direction de son maximum d'amplitude.

Les photographies de la figure 3 ne sont pas mesurables dans l'extraction fournie. Les relations de dépouillement sont données ci-dessous ; les estimations de puissance utilisant un bateau de référence sont distinguées des mesures sur le bateau photographié.

## Partie I — Analyse des données de sillages

**I.A – Généralités**

### Q1
#### Solution

Le nombre de Froude compare $U$ à une vitesse d'onde de gravité à l'échelle $L$. Son dénominateur donne donc, en ordre de grandeur,

$$\boxed{v_\varphi(\lambda=L)\sim\sqrt{gL}.}$$

### Q2
#### Solution

Pour un corps lâché sans vitesse initiale, sans frottement, la perte d'énergie potentielle sur une hauteur $L$ est égale au gain d'énergie cinétique : $mgL=mv_f^2/2$. Ainsi,

$$\boxed{v_f=\sqrt{2gL}.}$$

Les deux vitesses ont la **même dépendance en $g$ et $L$**, sans être nécessairement égales.

### Q3
#### Solution

Le **nombre de Reynolds** est

$$\boxed{\mathrm{Re}=\frac{\rho UL}{\eta}=\frac{UL}{\nu},}$$

où $\eta$ et $\nu$ sont les viscosités dynamique et cinématique. Il compare l'inertie convective, d'ordre $\rho U^2/L$ par unité de volume, aux forces visqueuses, d'ordre $\eta U/L^2$ par unité de volume.

**I.B – Observation des sillages**

### Q4
#### Solution

**Longueur.** Sur une même vue, relever la longueur graphique $b$ d'une barre représentant la distance $S$ et la longueur graphique $\ell$ de la coque, de la proue à la poupe, sans l'écume. Alors

$$\boxed{L=S\frac{\ell}{b}.}$$

Si la barre est sur un autre zoom, transférer l'échelle à l'aide d'un segment identifiable sur les deux vues. Encadrer les positions des extrémités de coque et de barre ; au premier ordre, une majoration de l'incertitude de lecture est $\Delta L/L\lesssim\Delta\ell/\ell+\Delta b/b$.

**Demi-angle.** Tracer l'axe de symétrie du sillage. À distance longitudinale $d$ du sommet, mesurer la demi-largeur $w$ entre l'axe et une branche brillante :

$$\boxed{\alpha=\arctan(w/d).}$$

Recommencer sur les deux branches ; les droites extrêmes compatibles avec leur épaisseur encadrent $\alpha$.

**Vitesse.** Mesurer, normalement aux crêtes, une distance physique $s$ couvrant $n$ intervalles : $\lambda=s/n$. La normale aux crêtes fait l'angle $\theta$ avec la direction d'avancement. Les relations (I.1) donnent

$$\boxed{U=\frac{1}{\cos\theta}\sqrt{\frac{g\lambda}{2\pi}}.}$$

On peut encadrer $U$ en faisant varier $\lambda$ et $\theta$ dans leurs intervalles de lecture. Si les ondes axiales sont identifiables, leur longueur d'onde donne directement $U=\sqrt{g\lambda_g/(2\pi)}$.

**Limite numérique.** La légende de l'annexe 1 indique **environ $9^\circ$** pour la vedette illustrée sur le lac Ontario. C'est un repère pour le demi-angle, pas une mesure indépendante sur la figure 3 du sujet. Les contours, les crêtes et les longueurs des barres manquent dans l'extraction : ni $L$, ni $U$, ni leurs incertitudes numériques ne peuvent y être mesurés.

### Q5
#### Solution

En abscisse on porte $\mathrm{Fr}$, en ordonnée $\alpha$ en degrés. Les mesures de Q4 donneraient

$$\boxed{\mathrm{Fr}=\frac{U}{\sqrt{gL}}=\frac{1}{\cos\theta}\sqrt{\frac{\lambda}{2\pi L}}.}$$

Un demi-angle voisin de $9^\circ$ est nettement inférieur au plateau de Kelvin de $19{,}47^\circ$ ; sur la tendance de l'annexe, il correspond à la branche rapide, $\mathrm{Fr}\gtrsim0{,}5$, d'ordre unité. **L'abscisse expérimentale propre au cliché reste indéterminée** sans les mesures de Q4.

**I.C – Capillarité**

### Q6
#### Solution

La tension superficielle est le travail réversible à fournir par unité d'aire créée à l'interface, à température et composition fixées. C'est aussi une force par unité de longueur, tangente à l'interface et normale à la ligne sur laquelle elle s'exerce :

$$\boxed{[\gamma]=\mathrm{J\,m^{-2}}=\mathrm{N\,m^{-1}}.}$$

### Q7
#### Solution

La pression d'inertie est d'ordre $\rho U^2$ et la pression capillaire associée à une courbure d'ordre $1/L$ est d'ordre $\gamma/L$. Leur rapport, sans dimension, est le **nombre de Weber** :

$$\boxed{\mathrm{We}=\frac{\rho U^2L}{\gamma}.}$$

### Q8
#### Solution

En éliminant $U$, on obtient $\mathrm{We}=\rho gL^2\mathrm{Fr}^2/\gamma$. Pour situer le résultat sans inventer une mesure, notons $L_0=52\ \mathrm{ft}\simeq16\ \mathrm m$ la longueur citée en Q14. Pour $L\sim L_0$ et $\mathrm{Fr}\sim1$, on trouve **quelques $10^7$**. Même à l'échelle du mètre et du mètre par seconde, le rapport serait déjà de l'ordre de $10^4$.

**La tension superficielle est négligeable à l'échelle du sillage de cette vedette**, non nécessairement pour des rides très courtes. La valeur spécifique au cliché nécessite $U$ et $L$.

**I.D – Force de trainée de vague**

### Q9
#### Solution

Le déplacement de l'eau par rapport à la surface horizontale augmente son **énergie potentielle de pesanteur**. La pesanteur est ici la force de rappel.

### Q10
#### Solution

Par unité de longueur de crête, la section d'eau soulevée est d'ordre $a\lambda$ et son déplacement vertical caractéristique d'ordre $a$. L'énergie potentielle par unité de longueur de crête est donc

$$\boxed{E'_p\sim\rho g a^2\lambda.}$$

### Q11
#### Solution

Une longueur d'onde est parcourue dans un temps d'ordre $\lambda/U$ dans l'estimation du sujet. La source a pour seule taille caractéristique $L$. D'où

$$\boxed{f_{\rm vagues}\sim\frac{U}{\lambda}}$$

et une **largeur de crête initialement alimentée d'ordre $L$**.

### Q12
#### Solution

L'énergie d'une vague est d'ordre $E'_pL$, l'énergie cinétique ne modifiant qu'un facteur numérique. En multipliant par la fréquence de production,

$$\boxed{P_{\rm vagues}\sim\rho g a^2 L U.}$$

Cette puissance correspond à celle perdue par le navire contre la traînée : $P_{\rm vagues}=FU$ en régime permanent. La norme de la force vaut donc

$$\boxed{F\sim\rho g a^2L.}$$

La force sur le navire est opposée à sa vitesse.

### Q13
#### Solution

Prenons à titre d'hypothèse $a\sim0{,}5\ \mathrm m$. Une normalisation utilisant seulement la longueur de référence $L_0$ de Q8 et la vitesse $U_0=\sqrt{gL_0}\simeq12{,}5\ \mathrm{m\,s^{-1}}$ donne

$$\boxed{P_{\rm vagues}\sim 5\times10^5\ \mathrm W
\left(\frac{a}{0{,}5\ \mathrm m}\right)^2
\frac{L}{L_0}\frac{U}{U_0}.}$$

Pour une vedette de cette taille à nombre de Froude voisin de un, l'estimation est donc de **quelques centaines de kilowatts**. Il ne s'agit pas d'une puissance mesurée sur la figure 3.

### Q14
#### Solution

La longueur du bateau de comparaison est $52\times0{,}3048\ \mathrm m\simeq15{,}85\ \mathrm m$. Avec le cheval anglais défini dans le sujet,

$$P_{\rm moteur}=715\times746\ \mathrm W\simeq5{,}33\times10^5\ \mathrm W.$$

C'est **le même ordre de grandeur** que l'exemple de Q13. Les vagues peuvent représenter une part importante de la résistance à l'avancement. La puissance nominale du moteur ne se confond pas avec la puissance rayonnée : il faut aussi compter le rendement propulsif, les autres traînées et l'incertitude sur $a$.

**I.E – Imagerie satellitaire**

### Q15
#### Solution

Posons $R=R_T+h$. La gravitation fournit l'accélération centripète, donc $4\pi^2R/T^2=\mathcal G M_T/R^2$. Il vient

$$\boxed{T=2\pi\sqrt{\frac{(R_T+h)^3}{\mathcal G M_T}}.}$$

Dans le modèle terrestre sphérique, $g=\mathcal G M_T/R_T^2$, d'où

$$\boxed{T=2\pi\sqrt{\frac{(R_T+h)^3}{gR_T^2}}.}$$

À $h=694\ \mathrm{km}$, on trouve **$T\simeq5{,}92\times10^3\ \mathrm s$, soit $98{,}6\ \mathrm{min}$**, en bon accord avec les $98{,}79\ \mathrm{min}$ de l'annexe.

### Q16
#### Solution

En visée verticale et aux petits angles, un détail au sol de largeur $r$ sous-tend l'angle $r/h$. Pour le produit panchromatique SPOT,

$$\boxed{\theta_r\simeq\frac{r}{h}=\frac{1{,}5}{694\times10^3}\ \mathrm{rad}\simeq2{,}2\times10^{-6}\ \mathrm{rad}.}$$

### Q17
#### Solution

Pour un objet lointain, l'image est pratiquement dans le plan focal. L'identification d'un pixel physique à un pixel du produit donnerait $r_p=f\theta_r$, soit

$$\boxed{f_{\rm équiv}\simeq\frac{hr_p}{r}\simeq5{,}6\ \mathrm m.}$$

Une longue focale peut être repliée par des miroirs. Cependant la focale instrumentale donnée indirectement dans l'annexe est $N_OD=16\times0{,}200\ \mathrm m=3{,}2\ \mathrm m$. **Le grandissement déduit du produit à $1{,}5\ \mathrm m$ n'est pas celui d'une correspondance directe avec un seul pixel physique du télescope décrit.**

### Q18
#### Solution

Pour une ouverture de diamètre $D$, la largeur angulaire de diffraction est d'ordre

$$\boxed{\theta_d\sim\frac{\lambda_o}{D}.}$$

Pour un disque, le **rayon** angulaire jusqu'au premier minimum de la tache d'Airy vaut $1{,}22\,\lambda_o/D$.

### Q19
#### Solution

Une largeur angulaire se traduit dans le plan focal par une largeur proportionnelle à $f\lambda_o/D$. Avec le nombre d'ouverture **$N_O=f/D=16$**,

$$\boxed{r_d=A N_O\lambda_o.}$$

La constante dépend de la définition de la taille ; $A=2{,}44$ correspond au diamètre jusqu'au premier anneau noir.

### Q20
#### Solution

$$\boxed{r_d=2{,}44\times16\times600\ \mathrm{nm}\simeq23\ \mathrm{\mu m}.}$$

Le diamètre de la tache représente **environ deux pas de pixel** de $12\ \mathrm{\mu m}$. La diffraction n'est donc pas négligeable à l'échelle de l'échantillonnage.

### Q21
#### Solution

Pour un même segment, la résolution est **$r=S/N$**, distance au sol divisée par le nombre de pixels de l'image. Si deux barres du même panneau, de longueurs graphiques $b_m$ et $b_p$, représentent respectivement $S$ mètres et $n$ pixels, alors

$$\boxed{r=\frac{S b_p}{n b_m}\quad\text{en mètres par pixel si }S\text{ est en mètres}.}$$

Les mentions « 100 m » et « 500 pixels » ne suffisent pas sans le rapport des longueurs de leurs repères. **La résolution numérique du cliché n'est pas établie.** On la comparerait à $1{,}5\ \mathrm{m/pixel}$ pour SPOT et à $0{,}41\ \mathrm{m/pixel}$ pour GeoEye 1, sans confondre zoom d'affichage et détail effectivement résolu. SPOT 7, lancé en 2014, ne peut avoir pris le cliché d'octobre 2013.

## Partie II — Modèle hydrodynamique des ondes de surface

**II.A – Champ des vitesses**

### Q22
#### Solution

Au repos, les termes d'accélération sont nuls. L'équilibre hydrostatique s'écrit

$$\boxed{\nabla p_0=\rho\vec g=-\rho g\vec u_z.}$$

### Q23
#### Solution

La pression à la surface plane au repos vaut $P_{\rm air}$. L'intégration de $dp_0/dz=-\rho g$ donne

$$\boxed{p_0(z)=P_{\rm air}-\rho gz.}$$

En présence d'ondes, c'est le profil de référence auquel s'ajoute $p_1$.

### Q24
#### Solution

Après soustraction de l'équilibre, l'accélération convective est du second ordre en vitesse perturbée. Il reste

$$\boxed{\rho\,\partial_t\vec v_1=-\nabla p_1.}$$

### Q25
#### Solution

L'équation est **linéaire et à coefficients indépendants du temps**. Les composantes de Fourier se superposent et chaque pulsation peut être étudiée séparément ; la partie réelle donne le champ physique.

### Q26
#### Solution

Avec la convention $\exp(j\omega t)$, la dérivation temporelle multiplie l'amplitude par $j\omega$. Pour $\omega\ne0$,

$$\boxed{\vec v_{1,0}=-\frac{\nabla p_{1,0}}{j\rho\omega}.}$$

### Q27
#### Solution

La vitesse harmonique est proportionnelle à un gradient ; son rotationnel est nul. On pose

$$\boxed{\vec v_1=\nabla\phi.}$$

En notation complexe, on peut choisir $\phi=-p_1/(j\rho\omega)$ ; le potentiel des vitesses est défini à une fonction du temps près.

### Q28
#### Solution

Le liquide est incompressible : $\nabla\cdot\vec v_1=0$. La divergence du gradient du potentiel donne

$$\boxed{\Delta\phi=0.}$$

### Q29
#### Solution

En **électrostatique dans le vide sans charge**, $\nabla\cdot\vec E=0$ et $\vec E=-\nabla V$ donnent $\Delta V=0$. En **conduction thermique stationnaire**, sans source et à conductivité $\kappa$ uniforme, la conservation du flux et la loi $\vec j_Q=-\kappa\nabla T$ donnent $\Delta T=0$.

### Q30
#### Solution

Le fond fixe est imperméable : la composante normale de la vitesse y est nulle. Ainsi

$$\boxed{\partial_z\phi(x,-h,t)=0.}$$

### Q31
#### Solution

Le gradient de $\phi$ est la vitesse du liquide. Une vitesse croissant sans limite vers $x=+\infty$ ou $x=-\infty$ serait incompatible avec l'hypothèse de petite perturbation. **C'est le gradient qui doit rester borné.**

### Q32
#### Solution

Écrivons $G(z)$ pour le facteur vertical. La séparation dans l'équation de Laplace donne $f''/f=-G''/G$. Pour une onde non uniforme bornée en vitesse sur tout l'axe, le facteur horizontal est oscillant : on pose $f''/f=-k^2$ avec $k>0$. Le signe opposé donnerait des exponentielles croissantes à l'une des deux extrémités de l'axe.

L'équation $G''-k^2G=0$ a pour solutions des combinaisons de $\cosh(k(z+h))$ et $\sinh(k(z+h))$. La condition $G'(-h)=0$ élimine le sinus hyperbolique :

$$\boxed{G(z)=A\cosh(k(z+h)).}$$

### Q33
#### Solution

La solution horizontale vérifie $f''+k^2f=0$. Pour le mode considéré, en notation complexe,

$$\boxed{\phi=\cosh(k(z+h))\left(C_+e^{-jkx}+C_-e^{jkx}\right)e^{j\omega t}.}$$

Les amplitudes sont complexes et le potentiel physique est la partie réelle. Le **nombre d'onde** $k=2\pi/\lambda$ fixe la période spatiale. Le cas séparé $k=0$ n'est pas une onde propagative de longueur d'onde finie.

### Q34
#### Solution

Il s'agit de **deux ondes progressives de sens opposés selon $x$**, susceptibles de former une onde stationnaire. La profondeur module leur amplitude, pas leur phase. Le facteur vertical normalisé $\cosh(k(z+h))/\cosh(kh)$ décroît de la surface vers le fond ; à profondeur infinie il tend vers $e^{kz}$, avec une longueur de pénétration $1/k$.

**II.B – Relation de dispersion**

### Q35
#### Solution

Avec $\vec v_1=\nabla\phi$, Euler linéarisée donne $\nabla(\rho\partial_t\phi+P+\rho gz)=0$. Le terme entre parenthèses est indépendant de l'espace ; par choix de l'origine du potentiel, on fixe sa valeur à $P_{\rm air}$ :

$$\boxed{\rho\partial_t\phi+P+\rho gz=P_{\rm air}.}$$

À la surface réelle $P=P_{\rm air}$, d'où, au premier ordre, $\partial_t\phi(x,0,t)+g\zeta=0$. La surface est matérielle : $\partial_t\zeta+v_x\partial_x\zeta=v_z$, soit à cet ordre $\partial_t\zeta=\partial_z\phi(x,0,t)$. En dérivant la condition de pression par rapport au temps,

$$\boxed{\partial_{tt}\phi+g\partial_z\phi=0\quad\text{à la surface, évaluée en }z=0.}$$

### Q36
#### Solution

La condition précédente donne $-\omega^2\cosh(kh)+gk\sinh(kh)=0$ pour un mode non nul. Ainsi,

$$\boxed{\omega^2=gk\tanh(kh).}$$

### Q37
#### Solution

La **vitesse de phase** $v_\varphi=\omega/k$ est celle d'un point de phase constante d'une onde progressive. La **vitesse de groupe** $v_g=d\omega/dk$ est celle de l'enveloppe d'un paquet de faible largeur spectrale, qui transporte l'énergie dans ce modèle. Pour la branche de pulsation positive,

$$\boxed{v_\varphi=\sqrt{\frac{g}{k}\tanh(kh)}.}$$

### Q38
#### Solution

Pour $kh\gg1$, $\tanh(kh)$ tend vers un. En eaux profondes,

$$\boxed{\omega^2=gk,}$$

$$\boxed{v_\varphi=\sqrt{\frac{g}{k}}=\sqrt{\frac{g\lambda}{2\pi}}.}$$

Les ondes sont dispersives.

### Q39
#### Solution

Notons $v_\infty=\sqrt{g/k}$. Rapportée à la vitesse exacte $v_\varphi(h)$, l'erreur vaut $1/\sqrt{\tanh(kh)}-1$. Elle est inférieure ou égale à $e$ pour $h\ge h_\infty$, avec

$$\boxed{h_\infty=\frac{1}{k}\operatorname{artanh}\!\left(\frac{1}{(1+e)^2}\right).}$$

À $e=0{,}01$, **$h_\infty/\lambda\simeq0{,}37$**. Si l'erreur est rapportée à $v_\infty$, l'argument de l'argument tangente hyperbolique devient $(1-e)^2$, avec le même rapport arrondi.

### Q40
#### Solution

Une diminution de $h$ diminue la célérité à $k$ fixé. Pour une onde de fréquence fixée arrivant vers le rivage, la relation de dispersion impose une augmentation de $k$ : **la vague ralentit et sa longueur d'onde raccourcit**. En eau peu profonde, $\tanh(kh)\simeq kh$, donc

$$\boxed{v_\varphi\simeq\sqrt{gh}.}$$

Le déferlement éventuel n'est pas décrit par le modèle linéaire.

## Partie III — Sillages en V

**III.A – Cas des ondes acoustiques**

### Q41
#### Solution

Il faut **abandonner l'incompressibilité** : la propagation du son met en jeu de petites variations de masse volumique associées aux variations de pression.

### Q42
#### Solution

Pour les perturbations acoustiques réversibles et adiabatiques, on utilise la compressibilité isentropique, à entropie massique $s$ constante :

$$\boxed{\chi_s=\frac{1}{\rho}\left(\frac{\partial\rho}{\partial P}\right)_s.}$$

La conservation locale de la masse s'écrit $\partial_t\rho+\nabla\cdot(\rho\vec v)=0$, soit ici

$$\boxed{\partial_t\rho+\partial_x(\rho v)=0.}$$

### Q43
#### Solution

On pose $\rho=\rho_0+\rho_1$, $P=P_0+p$ et $v=v_1$, les perturbations étant petites autour de l'état homogène au repos. Au premier ordre, les produits de perturbations disparaissent. Conservation de la masse, équation d'Euler et réponse isentropique donnent respectivement

$$\partial_t\rho_1+\rho_0\partial_xv_1=0,$$

$$\rho_0\partial_t v_1=-\partial_xp,$$

$$\rho_1=\rho_0\chi_s p.$$

En substituant la troisième relation dans la première, on obtient $\partial_t p=-\partial_xv_1/\chi_s$. En dérivant Euler par rapport au temps,

$$\boxed{\partial_{tt}v_1-\frac{1}{\rho_0\chi_s}\partial_{xx}v_1=0.}$$

### Q44
#### Solution

L'identification à l'équation de d'Alembert donne

$$\boxed{c=\frac{1}{\sqrt{\rho_0\chi_s}}.}$$

Dans l'air à température ambiante, **$c\simeq340\ \mathrm{m\,s^{-1}}$**.

### Q45
#### Solution

La substitution d'une onde en $\exp(j(\omega t-kx))$ donne

$$\boxed{\omega^2=c^2k^2.}$$

Sur la branche se propageant vers les $x$ croissants, $\omega=ck$. La propagation est **non dispersive** : vitesses de phase et de groupe sont égales et indépendantes de la fréquence.

### Q46
#### Solution

**Construction en coupe par un plan contenant la trajectoire.** Placer l'avion en $N$, d'abscisse $x_N$, et marquer ses positions passées $C_n$ aux abscisses $x_N-Un\Delta t$ pour $n=1,2,3$. Tracer le cercle de centre $C_n$ et de rayon $cn\Delta t$ pour chaque $n$. Les surfaces en trois dimensions sont les sphères correspondantes.

Pour $U<c$, les cercles sont **emboîtés**, les plus anciens étant les plus grands ; $N$ est intérieur à chacun. Les fronts successifs sont plus rapprochés à l'avant qu'à l'arrière.

### Q47
#### Solution

Pour deux émissions espacées de $T_0$, les distances entre fronts sur l'axe sont $(c-U)T_0$ à l'avant et $(c+U)T_0$ à l'arrière. Les fronts passent à la vitesse $c$ devant un récepteur immobile. Avec $f_0=1/T_0$,

$$\boxed{f_{\rm avant}=\frac{f_0}{1-U/c},}$$

$$\boxed{f_{\rm arrière}=\frac{f_0}{1+U/c}.}$$

Le son est plus aigu à l'approche, plus grave à l'éloignement : c'est l'effet Doppler.

### Q48
#### Solution

Tracer les mêmes cercles de centres $C_n$ et de rayons $cn\Delta t$. Cette fois $NC_n>cn\Delta t$ et même le point le plus avancé de chaque cercle est derrière $N$. Les deux tangentes issues de $N$ à l'un des cercles sont tangentes à tous par homothétie. Leur rotation autour de la trajectoire engendre **le cône de Mach**, de sommet $N$, ouvert vers l'arrière.

### Q49
#### Solution

Soit $A$ le point de tangence sur la sphère d'âge $\tau$, de centre $C$. Le triangle $NAC$ est rectangle en $A$, avec $CA=c\tau$ et $CN=U\tau$. Le demi-angle du cône vérifie $\sin\alpha=CA/CN$, donc

$$\boxed{\alpha=\arcsin(1/M)\qquad(M>1).}$$

**III.B – Les ondes de surface**

### Q50
#### Solution

Pour une onde plane progressive dans le sens de $\vec k$, avec notre convention temporelle, la phase est

$$\boxed{\Phi(\vec r,t)=\omega t-\vec k\cdot\vec r+\Phi_0.}$$

### Q51
#### Solution

Le navire part de $O$, d'où $\vec r=\vec U t+\vec r'$. Ainsi,

$$\Phi=(\omega-\vec k\cdot\vec U)t-\vec k\cdot\vec r'+\Phi_0.$$

À $\vec r'$ fixé, la phase est indépendante du temps si

$$\boxed{\omega=\vec U\cdot\vec k.}$$

### Q52
#### Solution

Le produit scalaire vaut $Uk\cos\theta$. En divisant la condition de stationnarité par $k$,

$$\boxed{v_\varphi(k)=U\cos\theta.}$$

### Q53
#### Solution

Comme $v_\varphi^2=g/k=g\lambda/(2\pi)$, on obtient $\lambda=(2\pi U^2/g)\cos^2\theta$. Pour la composante axiale, $\theta=0$, d'où

$$\boxed{\lambda_g=\frac{2\pi U^2}{g}.}$$

La stationnarité impose $\cos\theta>0$ pour $\omega>0$, donc

$$\boxed{\cos\theta=\sqrt{\frac{\lambda}{\lambda_g}}.}$$

### Q54
#### Solution

Le point de phase $M$ est à la distance $OM=v_\varphi t$ ; le navire a parcouru $ON=Ut$. Par Q52, $OM=ON\cos\theta$. Ainsi $M$ est la projection orthogonale de $N$ sur la droite $(OM)$.

**Construction : tracer par $M$ la perpendiculaire à $(OM)$ ; son intersection avec le demi-axe de déplacement issu de $O$ est $N$.**

### Q55
#### Solution

Le triangle $OMN$ est rectangle en $M$. Avec $\beta=\widehat{ONM}$ mesuré depuis l'axe arrière du bateau,

$$\boxed{\beta=\frac{\pi}{2}-\theta}$$

sur le demi-sillage où $\theta\ge0$.

### Q56
#### Solution

Pour $k>0$, $\omega=\sqrt{gk}$. Par dérivation,

$$\boxed{v_g=\frac{\mathrm d\omega}{\mathrm dk}=\frac12\sqrt{\frac{g}{k}}=\frac{v_\varphi}{2}.}$$

### Q57
#### Solution

Le maximum de l'enveloppe a parcouru $OP=v_gt=OM/2$ dans la direction de $\vec k$. **Placer $P$ au milieu du segment $[OM]$, puis tracer $NP$ ; $\alpha=\widehat{ONP}$.**

### Q58
#### Solution

Le triangle $NMP$ est rectangle en $M$. Son angle en $N$ est $\beta-\alpha$. Comme $MP=OM/2$,

$$\boxed{\tan(\beta-\alpha)=\frac{MP}{NM}=\frac12\tan\beta.}$$

### Q59
#### Solution

Les angles considérés étant aigus, l'inversion de la tangente donne

$$\boxed{\alpha=\beta-\arctan\!\left(\frac{\tan\beta}{2}\right).}$$

### Q60
#### Solution

Posons $x=\tan\beta$ et $y=\tan\alpha$. La tangente de la différence de Q59 donne $y=x/(2+x^2)$, pour $x\ge0$. Sa dérivée vaut

$$y'(x)=\frac{2-x^2}{(2+x^2)^2}.$$

Le maximum est atteint en $x=\sqrt2$ et vaut $y_{\max}=1/(2\sqrt2)$. Puisque l'arctangente est croissante,

$$\boxed{\alpha_{\max}=\arcsin(1/3)\simeq19{,}47^\circ.}$$

### Q61
#### Solution

À l'extremum, des directions d'émission voisines envoient leurs paquets dans pratiquement la même direction vue du bateau. Il y a **concentration des rayons de groupe**, comme pour les rayons lumineux au voisinage de la déviation extrémale de l'arc-en-ciel. Si les modes correspondants sont alimentés, le bord du V est marqué à $19{,}47^\circ$ : c'est le sillage de Kelvin.

L'annexe trouve ce demi-angle pour $\mathrm{Fr}\lesssim0{,}5$. À grand $\mathrm{Fr}$, les longueurs d'onde requises près de l'angle de Kelvin, proportionnelles à $U^2/g$, deviennent grandes devant $L$ et sont peu excitées. Pour les ondes efficacement produites à l'échelle de la coque, $k$ est d'ordre $1/L$ ; Q52 donne alors $\cos\theta$ d'ordre $\sqrt{gL}/U$. Q55 et Q59 donnent, aux petits angles $\beta$ et $\alpha$, $\alpha\simeq\beta/2$. Ainsi **le demi-angle du maximum visible décroît en $1/\mathrm{Fr}$**, sans que la borne géométrique de Kelvin soit modifiée.

## Bilan

La dispersion des ondes de gravité en eau profonde impose $v_g=v_\varphi/2$. La stationnarité du sillage sélectionne la **phase**, mais la direction dans laquelle l'énergie arrive se construit avec le **groupe**. Leur combinaison fixe le demi-angle limite de Kelvin. La taille de la coque intervient à une autre étape : elle sélectionne les ondes assez fortement excitées pour que leur sillage soit visible.
