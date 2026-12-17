# Mines-Ponts PSI — Physique 1 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/05eab6b37337fd29157d0ad3fe4683758b8d6dd5#diff-cd6b4b410354b40d866ea7e750ff075fd086cc45ee68bd79c53a2443a610a9c8) |

## Présentation du sujet

L'épreuve, d'une durée de 3 h sans calculatrice, comporte 27 questions en trois parties indépendantes. La première relie le débit cardiaque à la dissipation visqueuse dans les capillaires. La deuxième étudie le mouvement des électrons dans un magnétron, d'abord dans une cavité vide de charge d'espace, puis en tenant compte du champ électrique du nuage électronique. La troisième détermine la force moyenne exercée sur une bobine fermée placée au-dessus d'une bobine alimentée en courant alternatif.

## Partie I — La circulation capillaire

### Q1
#### Solution

Pour une vitesse caractéristique $U$ et une longueur caractéristique $D$, le temps de convection de la quantité de mouvement est de l'ordre de $t_{\rm conv}=D/U$. Le temps de diffusion visqueuse est de l'ordre de $t_{\rm diff}=D^2/\nu$, où $\nu=\eta/\rho$ est la viscosité cinématique. Leur rapport $t_{\rm diff}/t_{\rm conv}$ donne

$$\boxed{\mathrm{Re}=\frac{\rho U D}{\eta}.}$$

Ce nombre sans dimension compare l'inertie convective aux effets visqueux, qui dominent pour $\mathrm{Re}\ll1$. Dans un tube circulaire, on prend conventionnellement pour $D$ le diamètre intérieur.

### Q2
#### Solution

En assimilant les capillaires à des tubes de même rayon $R=10^{-5}\,\mathrm m$, leur nombre $N$ se déduit de leur section cumulée $\Sigma$ :

$$N=\frac{\Sigma}{\pi R^2}\simeq 1{,}6\times10^9.$$

Leur longueur cumulée est $L_\Sigma=10^8\,\mathrm m$. La longueur moyenne est donc

$$\boxed{\bar\ell=\frac{L_\Sigma\pi R^2}{\Sigma}\simeq 6\,\mathrm{cm}.}$$

### Q3
#### Solution

À raison d'une contraction par seconde, le volume systolique de $100\,\mathrm{mL}$ donne un débit volumique total $Q_{\rm tot}=10^{-4}\,\mathrm{m^3\,s^{-1}}$. La vitesse débitante dans le réseau de capillaires équivalents est

$$U=\frac{Q_{\rm tot}}{\Sigma}=2\times10^{-4}\,\mathrm{m\,s^{-1}}.$$

Il en résulte, pour un capillaire,

$$\boxed{D_m=\rho\pi R^2 U\simeq 7\times10^{-11}\,\mathrm{kg\,s^{-1}}.}$$

Avec le diamètre $2R$,

$$\boxed{\mathrm{Re}=\frac{2\rho U R}{\eta}\simeq 3\times10^{-3}.}$$

**L'écoulement est laminaire, très largement dominé par la viscosité.**

### Q4
#### Solution

Pour $\vec v=v(r,z)\hat e_z$, l'incompressibilité impose $\operatorname{div}\vec v=\partial v/\partial z=0$. La vitesse ne dépend donc que de $r$. Comme l'écoulement est stationnaire et que chaque particule reste à rayon constant,

$$\boxed{\frac{\mathrm D\vec v}{\mathrm Dt}=v\frac{\partial v}{\partial z}\hat e_z=\vec 0.}$$

### Q5
#### Solution

Sur le cylindre fluide de rayon $r$ et de longueur $h$, la résultante axiale des pressions s'applique sur les bases. Le fluide extérieur exerce sur la surface latérale une contrainte tangentielle $\eta\,\mathrm dv/\mathrm dr$. En l'absence d'accélération, le bilan axial s'écrit

$$\pi r^2[P(z)-P(z+h)]+2\pi rh\,\eta\frac{\mathrm dv}{\mathrm dr}=0.$$

En divisant par $\pi r^2h$ puis en faisant tendre $h$ vers zéro, on trouve

$$\boxed{\frac{\mathrm dP}{\mathrm dz}=\frac{2\eta}{r}\frac{\mathrm dv}{\mathrm dr}.}$$

Le membre de gauche ne dépend que de $z$ et celui de droite que de $r$ : ils sont égaux à une constante, notée $p'$.

### Q6
#### Solution

On intègre $\mathrm dv/\mathrm dr=p'r/(2\eta)$ et on impose l'adhérence du fluide à la paroi fixe, $v(R)=0$ :

$$\boxed{v(r,z)=-\frac{1}{4\eta}\frac{\mathrm dP}{\mathrm dz}(R^2-r^2).}$$

Le profil est parabolique. Pour un écoulement vers les $z$ croissants, $p'<0$.

### Q7
#### Solution

L'intégration du débit massique sur la section donne

$$D_m=\rho\int_0^R v(r)\,2\pi r\,\mathrm dr=-\frac{\rho\pi R^4}{8\eta}\frac{\mathrm dP}{\mathrm dz}.$$

L'énoncé définit la résistance linéique par $|\mathrm dP/\mathrm dz|=R_uD_m$. Comme la pression décroît dans le sens de l'écoulement, on obtient

$$\boxed{R_u=\frac{8\eta}{\rho\pi R^4}.}$$

### Q8
#### Solution

Pour la longueur imposée $\ell=5\,\mathrm{cm}$, la chute de pression est $\Delta P=P(0)-P(\ell)=R_u\ell D_m$. En remplaçant $D_m$ par $\rho\pi R^2U$, on obtient

$$\boxed{\Delta P=\frac{8\eta\ell U}{R^2}\simeq 1{,}3\times10^3\,\mathrm{Pa}.}$$

**La pression est la plus élevée à l'entrée**, en $z=0$.

### Q9
#### Solution

Le débit volumique vaut $D_m/\rho$ sur chacune des bases. La pression fournit de la puissance à l'entrée et en retire à la sortie. Sa puissance nette est donc

$$\boxed{\mathcal P_{\rm cap}=\Delta P\,\frac{D_m}{\rho}.}$$

Avec $\Delta P=R_u\ell D_m$, il vient

$$\boxed{\mathcal P_{\rm cap}=\frac{R_u\ell D_m^2}{\rho}.}$$

### Q10
#### Solution

Les débits des capillaires du modèle s'ajoutent. La puissance totale nécessaire à leur irrigation est donc

$$\mathcal P_{\rm cap,tot}=\Delta P\,Q_{\rm tot}\simeq 0{,}13\,\mathrm W.$$

**Le cœur doit fournir une puissance hydraulique moyenne au moins de l'ordre de $0{,}1\,\mathrm W$** pour compenser ces seules pertes capillaires. L'ensemble des autres pertes de la circulation n'est pas évalué ici.

## Partie II — Le magnétron

On note $q=-e$ la charge de l'électron, avec $e>0$, et on oriente l'axe de sorte que $B_0>0$. La vitesse d'émission sera négligée.

### Q11
#### Solution

On utilise un solénoïde de révolution d'axe $(Oz)$, entourant la cavité, à spires serrées et uniformément réparties. Sa longueur doit être grande devant son rayon et la cavité doit être loin des extrémités. Pour $n_M$ spires par unité de longueur, le champ intérieur dans le vide vaut $\mu_0 n_M I$ :

$$\boxed{I=\frac{B_0}{\mu_0 n_M}.}$$

Le courant est continu et circule dans le sens positif autour de $(Oz)$ pour créer le champ selon $+\hat e_z$.

### Q12
#### Solution

On assimile les secteurs d'anode au même cylindre équipotentiel, en négligeant les effets de bord et des intervalles entre secteurs. Dans la cavité sans charge, le potentiel ne dépend que de $r$ et vérifie l'équation de Laplace :

$$\frac{\mathrm d}{\mathrm dr}\left(r\frac{\mathrm dV}{\mathrm dr}\right)=0.$$

Avec $V(a)=V_C$ et $V(b)=V_C+U_0$,

$$\boxed{V(r)=V_C+U_0\frac{\ln(r/a)}{\ln(b/a)}.}$$

Le champ électrique est radial, de composante $E_r=-U_0/[r\ln(b/a)]$.

### Q13
#### Solution

Le champ électrique est radial et la force magnétique est perpendiculaire à $\vec B_0$, donc à $(Oz)$. Ainsi $m_e\ddot z=0$. Dans l'approximation d'une émission sans vitesse axiale, $\dot z=0$ à tout instant : **le mouvement a lieu dans le plan $z=z(0)$.** Une vitesse axiale initiale non nulle serait conservée.

### Q14
#### Solution

Dans un référentiel galiléen, la dérivée du moment cinétique en un point fixe est la somme des moments des forces en ce point. En projection sur $(Oz)$, le champ électrique ne donne aucun moment. La force magnétique a pour composante azimutale $F_\theta=eB_0\dot r$, d'où

$$m_e\frac{\mathrm d}{\mathrm dt}(r^2\dot\theta)=eB_0r\dot r.$$

L'électron part de $r=a$ avec un moment cinétique négligeable. En posant $\omega_c=eB_0/m_e$, on obtient

$$\boxed{\dot\theta(r)=\frac{\omega_c}{2}\left(1-\frac{a^2}{r^2}\right).}$$

### Q15
#### Solution

La pulsation au voisinage de l'anode doit vérifier $\dot\theta(b)=2\pi f_0$. Il faut donc imposer

$$\boxed{B_0=\frac{4\pi m_e f_0}{e(1-a^2/b^2)}\simeq 0{,}18\,\mathrm T.}$$

On a utilisé $a/b=1/6$ et $f_0=2{,}45\,\mathrm{GHz}$.

### Q16
#### Solution

La force magnétique ne travaille pas et la force électrostatique dérive de l'énergie potentielle $-eV$. En négligeant les pertes par rayonnement, le bilan d'énergie depuis la cathode donne

$$\frac{m_e}{2}\left(\dot r^2+r^2\dot\theta^2\right)=e[V(r)-V(a)].$$

En utilisant Q12 et Q14, il vient

$$\boxed{\dot r=\pm\sqrt{\frac{2eU_0}{m_e}\frac{\ln(r/a)}{\ln(b/a)}-\frac{\omega_c^2}{4}\left(r-\frac{a^2}{r}\right)^2}.}$$

Le signe positif correspond au trajet vers l'anode.

### Q17
#### Solution

À la tension limite $U_\ast$, le rayon maximal atteint est $b$ : la vitesse **radiale** s'y annule. D'après Q16,

$$\boxed{U_\ast=\frac{eB_0^2}{8m_e}\left(b-\frac{a^2}{b}\right)^2.}$$

Pour $r>a$, la condition $\dot r^2\geq0$ de Q16 fixe une borne inférieure sur $U_0$, proportionnelle à $(r-a^2/r)^2/\ln(r/a)$. Avec $s=\ln(r/a)>0$, ce quotient est proportionnel à $\sinh^2(s)/s$.

Cette fonction est croissante puisqu'elle est le produit de deux facteurs positifs croissants, $\sinh s$ et $\sinh(s)/s=\int_0^1\cosh(su)\,\mathrm du$. À la tension $U_\ast$, on a donc $\dot r^2>0$ pour $a<r<b$.

À $U_\ast$ la trajectoire touche l'anode tangentiellement ; au-dessus, elle l'atteint avec une vitesse radiale non nulle. **Il faut choisir $U_0$ très légèrement inférieure à $U_\ast$.**

### Q18
#### Solution

Pour la rotation circulaire d'ensemble, $\vec v=\omega r\hat e_\theta$ et $\vec a=-\omega^2r\hat e_r$. La projection radiale de la loi de Lorentz est

$$-m_e\omega^2r=-e(E_r+\omega r B_0).$$

Les autres composantes de $\vec E$ sont nulles, d'où

$$\boxed{\vec E(r)=-\frac{m_e}{e}\omega(\omega_c-\omega)r\,\hat e_r.}$$

La composante radiale est bien linéaire en $r$.

### Q19
#### Solution

La différence de potentiel est l'opposé de l'intégrale de $E_r$ de $a$ à $b$ :

$$\boxed{U_0=\frac{m_e}{2e}\omega(\omega_c-\omega)(b^2-a^2).}$$

Pour $U_0>0$, la solution requiert $0<\omega<\omega_c$.

### Q20
#### Solution

En notant $n_e$ la densité particulaire, la densité de charge vaut $-en_e$. Le théorème de Gauss local donne

$$-en_e=\epsilon_0\frac{1}{r}\frac{\mathrm d(rE_r)}{\mathrm dr}.$$

D'après Q18 et Q19, $E_r=-2U_0r/(b^2-a^2)$. Il en résulte une densité uniforme dans l'anneau :

$$\boxed{n_e=\frac{4\epsilon_0U_0}{e(b^2-a^2)}.}$$

### Q21
#### Solution

Le courant azimutal $j_\theta=-en_e\omega r$ crée lui-même un champ axial. Dans l'approximation du cylindre long, $-\mathrm dB_z/\mathrm dr=\mu_0j_\theta$. La variation de champ à travers la couche électronique est donc

$$\delta B=B_z(b)-B_z(a)=\frac{\mu_0 en_e\omega}{2}(b^2-a^2).$$

D'après Q20, elle vaut $2U_0\omega/c^2$, où $c^{-2}=\mu_0\epsilon_0$. En posant $x=\omega/\omega_c$, Q19 donne

$$\frac{\delta B}{B_0}=\frac{\omega_c^2(b^2-a^2)}{c^2}x^2(1-x).$$

Sur $0<x<1$, la dérivée de $x^2(1-x)$ vaut $x(2-3x)$. Le maximum est donc atteint en $x=2/3$ et vaut $4/27$. Avec le champ de Q15, la correction est donc **au plus de l'ordre de $6\,\%$** du champ imposé, pris comme champ extérieur à la couche. **Négliger le champ propre est raisonnable en première approximation, mais il n'est pas nul.**

## Partie III — Lévitation magnétique

### Q22
#### Solution

Un moment dipolaire magnétique s'exprime en $\mathrm{A\,m^2}$, donc l'aimantation $\vec M$ en $\mathrm{A\,m^{-1}}$, comme l'excitation $\vec H$. La susceptibilité $\chi$, définie par $\vec M=\chi\vec H$, est **sans dimension**. On a

$$\boxed{\vec B=\mu_0(\vec H+\vec M).}$$

La perméabilité relative est le rapport à $\mu_0$ de la perméabilité $\mu$ telle que $\vec B=\mu\vec H$. Dans ce milieu,

$$\boxed{\mu_r=1+\chi.}$$

### Q23
#### Solution

Avec $\vec B=B_0(z)\hat e_z$, la conservation du flux magnétique impose $\mathrm dB_0/\mathrm dz=0$. Le champ $\vec B$ est uniforme. Comme la susceptibilité est uniforme, $\vec H=\vec B/(\mu_0\mu_r)$ et $\vec M=\chi\vec H$ le sont également.

On applique le théorème d'Ampère à $\vec H$ sur un contour parcourant le cylindre suivant sa hauteur et se refermant à l'extérieur, dont on néglige la contribution. En orientant les deux enroulements dans le même sens, on a $H_z\ell=N_1I_1+N_2I_2$. Ainsi, dans ce modèle,

$$\boxed{B_0=\frac{\mu_0\mu_r}{\ell}(N_1I_1+N_2I_2).}$$

### Q24
#### Solution

À la faible différence de rayon près, la section du noyau est $S=\pi R^2$. Le flux total lié à l'enroulement $i$ vaut $N_iSB_0$. En identifiant les coefficients des courants propre et mutuel dans ce flux pour chacune des deux bobines, on obtient

$$\boxed{L_i=\frac{\mu_0\mu_r N_i^2\pi R^2}{\ell},}$$

$$\boxed{M_0=\frac{\mu_0\mu_r N_1N_2\pi R^2}{\ell}.}$$

Ces inductances correspondent à un couplage idéal : $M_0^2=L_1L_2$.

### Q25
#### Solution

À $z$ fixé, le flux lié à la bobine 2 est $L_2I_2+M(z)I_1$. La loi de Faraday et la résistance $1/G$ donnent

$$L_2\frac{\mathrm dI_2}{\mathrm dt}+\frac{I_2}{G}=-M(z)\frac{\mathrm dI_1}{\mathrm dt}.$$

On pose $x=\omega G L_2$. En remplaçant $I_2$ par $I[\beta\sin(\omega t)-\alpha\cos(\omega t)]$, les coefficients en cosinus imposent $\alpha=x\beta$, ceux en sinus imposent $\beta+x\alpha=\omega GM(z)$. Ainsi,

$$\boxed{\beta(z)=\frac{\omega GM(z)}{1+x^2},}$$

$$\boxed{\alpha(z)=\frac{x\omega GM(z)}{1+x^2}.}$$

Le courant induit est donc

$$\boxed{I_2(z,t)=I\frac{\omega GM(z)}{1+x^2}\big[\sin(\omega t)-x\cos(\omega t)\big].}$$

### Q26
#### Solution

On modélise la bobine 2 par $N_2$ tours minces, coaxiaux, de même rayon $R$ et de même altitude. Dans l'approximation des régimes quasi stationnaires magnétiques, le temps de propagation à travers le dispositif est négligeable devant la période électrique. À un instant fixé, le flux du champ de la bobine 1 à travers **un tour** est alors $\phi(z)=M(z)I_1/N_2$. Sur un cylindre de rayon $R$ entre $z$ et $z+\mathrm dz$, la conservation du flux et la symétrie de révolution donnent

$$\frac{\partial\phi}{\partial z}+2\pi R B_r(R,z)=0.$$

Par conséquent, $B_r=-I_1 M'(z)/(2\pi R N_2)$. Avec $M=M_0 f$ et l'estimation de $M_0$ de Q24,

$$\boxed{B_r(R,z,t)\simeq-\frac{\mu_0\mu_r N_1R}{2\ell}\,I_1(t)\frac{\mathrm df}{\mathrm dz}.}$$

Le signe moins est imposé par l'orientation sortante sur la face latérale. On tient ici compte de la fuite de flux décrite par $f$ ; on ne suppose plus le champ rigoureusement axial partout.

### Q27
#### Solution

La force de Laplace sur les tours de la bobine 2 a pour composante axiale $F_z=-2\pi RN_2I_2 B_r$ ; les composantes radiales se compensent par symétrie. D'après Q26,

$$F_z=I_1 I_2 M'(z).$$

La moyenne du produit des courants vaut $-I^2\alpha(z)/2$. Avec $x=\omega G L_2$, on en déduit

$$\boxed{\langle\vec F\rangle=-\frac{I^2M_0^2}{2L_2}\frac{x^2}{1+x^2}\,f(z)f'(z)\,\hat e_z.}$$

**La force moyenne est ascendante là où $f'<0$** : elle tend à écarter les bobines et peut compenser le poids. Son intensité varie comme $f|f'|$. La seule décroissance de $f$ ne suffit pas à prouver la décroissance de la force avec l'altitude.

## Bilan

Le réseau capillaire du modèle dissipe environ $0{,}1\,\mathrm W$ ; la dépendance de la résistance en $R^{-4}$ rend ce bilan très sensible au rayon. Dans le magnétron, le moment cinétique fixe la fréquence de rotation, tandis que l'énergie fixe le rayon de retournement. Pour les bobines, c'est le gradient de l'inductance mutuelle, associé à la composante du courant induit en opposition de phase avec le courant imposé, qui détermine la poussée moyenne.
