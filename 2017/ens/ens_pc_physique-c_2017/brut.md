# ENS PC — Physique C 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L'épreuve de six heures porte sur les **ondes de surface**. La calculatrice est autorisée et les résultats numériques sont demandés à trois chiffres significatifs. Les 69 questions sont réparties en trois parties indépendantes. La première étudie le rappel par la pesanteur dans un tube en U puis le rappel capillaire d'une goutte. La deuxième établit la dispersion en eau profonde et analyse la propagation sur un fond de profondeur variable. La troisième part de la génération optique d'une fréquence somme pour établir les conditions d'interaction entre trois vagues.

## Partie I — Oscillations d’un volume de fluide

### 1.1 — Oscillations d’un liquide dans un tube en U sous l’effet de la gravité

### 1.1.1 — Détermination de la pulsation propre du système

### Q1

#### Solution

Le liquide placé au-dessus de son niveau d’équilibre dans la branche gauche descend pendant que le liquide de droite monte. Au passage par l’équilibre, la vitesse est maximale. L’inertie fait alors descendre le liquide de gauche sous son niveau d’équilibre. Le mouvement s’inverse à l’extrémité de la course, puis se répète en l’absence de dissipation. **La surface libre oscille autour de $z=0$.**

### Q2

#### Solution

En mesurant chaque déplacement à partir de son niveau d’équilibre, la conservation du volume impose $S\eta+S\eta_{\rm d}=0$. La surface de droite se déplace donc de $-\eta$. L’incompressibilité et l’imperméabilité des parois imposent le même débit à travers toutes les sections. Dans le modèle unidimensionnel, où la vitesse axiale est uniforme sur une section, sa norme est la même en tout point puisque $S$ est constante. Dans la branche gauche, la vitesse de la surface est $\dot\eta$ selon $\vec e_z$, d’où

$$\boxed{\vec v_{\mathrm{g}}(t)=\dot\eta(t)\,\vec e_z}$$

### Q3

#### Solution

Dans tout le tube, la norme de la vitesse vaut $|\dot\eta|$. La masse totale en mouvement vaut $\rho SL$. Ainsi

$$\boxed{E_c=\frac12\rho SL\,\dot\eta^2}$$

### Q4

#### Solution

Les surfaces libres ont la même altitude à l’équilibre puisque les deux branches communiquent et débouchent à la même pression. Avec l’équilibre comme référence d’énergie, les variations des deux branches se calculent par des intégrales orientées. La partie qui demeure remplie a une contribution constante.

$$E_g=\rho g S\int_0^{\eta}z\,\mathrm dz+\rho g S\int_0^{-\eta}z\,\mathrm dz$$

$$\boxed{E_g=\rho g S\eta^2}$$

### Q5

#### Solution

La pression atmosphérique identique aux deux extrémités fournit une puissance totale nulle, car les débits aux deux surfaces sont opposés. Les parois fixes ne fournissent aucun travail dans le modèle sans frottement. La conservation de l’énergie donne

$$0=\rho S\dot\eta\bigl(L\ddot\eta+2g\eta\bigr)$$

Sur les intervalles où le liquide est en mouvement, on obtient l’équation suivante, qui se prolonge aux instants de rebroussement par continuité.

$$\boxed{\ddot\eta+\frac{2g}{L}\eta=0}$$

La surface est lâchée à $\eta(0)=\eta_0$ avec $\dot\eta(0)=0$. La composante en sinus s’annule.

$$\boxed{\eta(t)=\eta_0\cos\!\left(t\sqrt{\frac{2g}{L}}\right)}$$

### Q6

#### Solution

$$\boxed{\omega^2=\frac{2g}{L}}$$

$$T=2\pi\sqrt{\frac{L}{2g}}$$

Pour $L=2\,\mathrm m$,

$$\boxed{T=2{,}01\,\mathrm s}$$

### Q7

#### Solution

**L’expérience est réalisable** avec un tube en U transparent. Une période de l’ordre de deux secondes suffit pour observer le mouvement directement. La viscosité du liquide, les frottements aux parois et les pertes accrues dans le coude amortissent les oscillations. Les ménisques et leur interaction avec la paroi peuvent modifier la différence de pression entre les colonnes ou gêner le déplacement de la ligne de contact, surtout si le tube est étroit. Des mouvements transversaux ou des déformations des surfaces libres peuvent apparaître si la géométrie ou l’amplitude éloigne l’écoulement du modèle unidimensionnel.

### 1.1.2 — Approche historique des vagues de gravité par Newton

### Q8

#### Solution

Un pendule simple de longueur $\ell$ a pour pulsation aux petits angles

$$\omega_{\rm p}=\sqrt{\frac{g}{\ell}}$$

En prenant $\ell=L/2$, on retrouve la pulsation $\sqrt{2g/L}$ du liquide. **Les périodes sont égales**, comme l’énonce Newton.

### Q9

#### Solution

Les états extrêmes opposés des tubes fictifs sont séparés d’une demi-période. Pour $L=\lambda/2$, le temps $\Delta t=T/2$ vaut

$$\boxed{\Delta t=\frac{\pi}{2}\sqrt{\frac{\lambda}{g}}}$$

A et B étant une crête et un creux successifs, cela correspond à un déplacement des crêtes de $\lambda/2$. La vitesse de phase $c_\phi=\lambda/(2\Delta t)$ est donc

$$\boxed{c_\phi=\frac{\sqrt{g\lambda}}{\pi}}$$

**La vitesse est proportionnelle à $\sqrt{\lambda}$.**

### Q10

#### Solution

En utilisant $\omega=kc_\phi$ et $\lambda=2\pi/k$, le modèle de Newton donne

$$\boxed{\omega^2=\frac{2}{\pi}gk}$$

La dépendance en $k$ est celle des ondes de gravité en eau profonde. Le préfacteur de $\omega$ est $\sqrt{2/\pi}$ fois celui de la loi $\omega=\sqrt{gk}$.

### 1.2 — Oscillations d’une goutte

### 1.2.1 — Introduction à la capillarité

### Q11

#### Solution

À masse volumique et masse fixées, le volume est constant. L’énergie dominante, $\gamma S$, diminue lorsque l’aire $S$ de l’interface diminue. **La sphère minimise l’aire à volume donné**, ce qui explique la forme d’équilibre lorsque le contact est négligeable et que la capillarité domine.

### Q12

#### Solution

L’aire exposée est celle de la sphère puisque le contact est assimilé à un point.

$$\boxed{E_T=4\pi\gamma R^2}$$

Le point de contact fixe l’origine des altitudes. Le centre de masse se trouve à l’altitude $R$ et la masse vaut $4\pi\rho R^3/3$.

$$\boxed{E_g=\frac{4\pi}{3}\rho gR^4}$$

### Q13

#### Solution

$$\frac{E_g}{E_T}=\frac{\rho g R^2}{3\gamma}$$

En prenant l’égalité des énergies comme critère de comparaison,

$$\boxed{R_{\rm c}=\sqrt{3}\,L_c}$$

Pour l’eau, $R_{\rm c}=4{,}69\,\mathrm{mm}$. **La gravité est négligeable pour $R\ll R_{\rm c}$.** Le rayon trouvé fournit une échelle de déformation par la pesanteur.

### 1.2.2 — Modes de vibration d’une goutte cylindrique

### Q14

#### Solution

À hauteur $h$ constante, la conservation du volume équivaut à celle de l’aire de la base.

$$\pi R_0^2=\frac12\int_0^{2\pi}\bigl(R_1+a_n\cos(n\theta)\bigr)^2\,\mathrm d\theta$$

Le terme linéaire en $\cos(n\theta)$ s’intègre à zéro. L’intégrale de $\cos^2(n\theta)$ vaut $\pi$. Avec $R_1>0$, il vient

$$R_1=\sqrt{R_0^2-\frac{a_n^2}{2}}$$

$$\boxed{R_1=R_0-\frac{a_n^2}{4R_0}+O\!\left(\frac{a_n^4}{R_0^3}\right)}$$

### Q15

#### Solution

À temps fixé, le déplacement est $\mathrm dR\,\vec e_r+R\,\mathrm d\theta\,\vec e_\theta$. Sa norme, pour $\mathrm d\theta>0$, donne

$$\boxed{\mathrm dl=R\sqrt{1+\frac{1}{R^2}\left(\frac{\partial R}{\partial\theta}\right)^2}\,\mathrm d\theta}$$

### Q16

#### Solution

L’aire latérale vaut $h\int_0^{2\pi}\mathrm dl$. À l’ordre deux, pour $n$ fixé,

$$\mathrm dl\simeq\left[R+\frac{(\partial_\theta R)^2}{2R_0}\right]\mathrm d\theta$$

L’intégrale de $R-R_0$ vaut $2\pi(R_1-R_0)$ et celle de $(\partial_\theta R)^2$ vaut $\pi n^2a_n^2$. Avec Q14, la variation d’aire est donc

$$\boxed{\Delta S_{\rm lat}=\frac{\pi h a_n^2}{2R_0}\left(n^2-1\right)}$$

Les deux bases conservent leur aire. On mesure $E_T$ à partir de l’état circulaire.

$$\boxed{E_T=\frac{\gamma\pi h a_n^2}{2R_0}\left(n^2-1\right)}$$

### Q17

#### Solution

L’incompressibilité impose $\operatorname{div}\vec v=0$. Puisque $\vec v=-\operatorname{grad}\phi$,

$$\boxed{\Delta\phi=0}$$

### Q18

#### Solution

Avec $\phi=b_n(r,t)\cos(n\theta)$ et aucune dépendance en $z$, l’équation radiale est

$$\partial_r^2 b_n+\frac{1}{r}\partial_r b_n-\frac{n^2}{r^2}b_n=0$$

L’insertion de $r^p$ donne $p^2-n^2=0$. Comme le domaine contient son axe, on retient la branche régulière $p=n$.

$$\boxed{b_n(r,t)=c_n(t)r^n}$$

### Q19

#### Solution

Une particule du contour vérifie $r-R(t,\theta)=0$ tout au long de son mouvement. La dérivation le long de sa trajectoire fournit

$$v_r(R,\theta,t)=\partial_t R+\frac{v_\theta(R,\theta,t)}{R}\,\partial_\theta R$$

Au premier ordre, le terme tangentiel est quadratique en l’amplitude, et $\dot R_1$ l’est aussi. On évalue donc la vitesse sur le cylindre de rayon $R_0$.

$$v_r(R_0,\theta,t)=\dot a_n\cos(n\theta)$$

La vitesse radiale donnée par le potentiel vaut $-n c_n(t)R_0^{n-1}\cos(n\theta)$ sur ce cylindre. Par identification,

$$\boxed{\phi(r,\theta,t)=-\frac{\dot a_n(t)}{nR_0^{n-1}}\,r^n\cos(n\theta)}$$

### Q20

#### Solution

En notant $V(t)$ le domaine occupé par le liquide,

$$\boxed{E_c=\frac{\rho}{2}\iiint_{V(t)}\lvert\operatorname{grad}\phi\rvert^2\,\mathrm d\tau}$$

À l’ordre deux en l’amplitude, on peut intégrer sur le cylindre au repos, puisque l’intégrande est déjà quadratique.

### Q21

#### Solution

$$\operatorname{div}(\phi\operatorname{grad}\phi)=\lvert\operatorname{grad}\phi\rvert^2+\phi\Delta\phi$$

L’équation de Laplace annule le dernier terme. Ainsi

$$\boxed{\lvert\operatorname{grad}\phi\rvert^2=\operatorname{div}(\phi\operatorname{grad}\phi)}$$

### Q22

#### Solution

Le théorème de Green-Ostrogradsky appliqué sur le cylindre non déformé $V_0$ donne, à l’ordre deux,

$$E_c=\frac{\rho}{2}\iint_{\partial V_0}\phi\,\partial_\nu\phi\,\mathrm dS$$

Les bases ne contribuent pas puisque $\partial_z\phi=0$. Sur la paroi latérale, $\mathrm dS=R_0\,\mathrm d\theta\,\mathrm dz$ et $\partial_\nu=\partial_r$.

D’après Q19, $\phi(R_0,\theta,t)=-(R_0/n)\dot a_n\cos(n\theta)$ et $\partial_r\phi(R_0,\theta,t)=-\dot a_n\cos(n\theta)$.

L’intégrale angulaire du carré du cosinus donne $\pi$ et l’intégrale en $z$ donne $h$.

$$\boxed{E_c=\frac{\rho\pi hR_0^2}{2n}\dot a_n^2}$$

### Q23

#### Solution

Avec les frottements et la dissipation négligés, $E_c+E_T$ est constante dans le modèle considéré. En dérivant les résultats de Q16 et Q22, on obtient

$$0=\dot a_n\left(\frac{\rho\pi hR_0^2}{n}\ddot a_n+\frac{\gamma\pi h}{R_0}(n^2-1)a_n\right)$$

L’équation du mode s’obtient sur les intervalles où $\dot a_n\ne0$ et se prolonge aux extrema par continuité.

$$\boxed{\ddot a_n+\omega_n^2 a_n=0}$$

$$\boxed{\omega_n^2=\frac{\gamma n(n^2-1)}{\rho R_0^3}}$$

### Q24

#### Solution

$$f_n=\frac{1}{2\pi}\sqrt{\frac{\gamma n(n^2-1)}{\rho R_0^3}}$$

Avec $R_0=5{,}00\times10^{-3}\,\mathrm m$ et $\gamma=72\times10^{-3}\,\mathrm{N\,m^{-1}}$,

$$\boxed{f_3=18{,}7\,\mathrm{Hz}}$$

$$\boxed{f_7=70{,}0\,\mathrm{Hz}}$$

### Q25

#### Solution

Sur le contour de référence, l’abscisse curviligne est $s=R_0\theta$. La phase spatiale vaut $n\theta$ et s’écrit $k_ns$. Il y a $n$ longueurs d’onde sur le périmètre $2\pi R_0$.

$$\boxed{k_n=\frac{n}{R_0}}$$

L’expression de Q23 devient

$$\boxed{\omega_n^2=\frac{\gamma}{\rho}\left(k_n^3-\frac{k_n}{R_0^2}\right)}$$

### Q26

#### Solution

L’hypothèse $\lambda_n\ll2\pi R_0$ signifie $n\gg1$. Le rapport de la correction en $k_n/R_0^2$ au terme principal en $k_n^3$ vaut $1/n^2$. Il reste

$$\boxed{\omega_n\simeq\sqrt{\frac{\gamma}{\rho}}\,k_n^{3/2}}$$

## Partie II — Ondes de surface

### 2.1 — Vagues en régime d’eau profonde

### 2.1.1 — Cinématique

### Q27

#### Solution

En reportant le potentiel de l’énoncé dans $\Delta\phi=0$ et en identifiant le facteur du cosinus, on obtient

$$f''-k^2f=0.$$

La solution générale est $C_+e^{kz}+C_-e^{-kz}$. Le second terme donnerait une vitesse divergente à grande profondeur, donc $C_-=0$. La condition $f(0)=1$ fixe $C_+=1$.

$$\boxed{f(z)=e^{kz}}$$

### Q28

#### Solution

Une particule de la surface vérifie $z_P(t)=\eta(x_P(t),t)$. En dérivant le long de son mouvement,

$$v_z(x,\eta,t)=\partial_t\eta+v_x(x,\eta,t)\partial_x\eta.$$

On note $\phi_x$ et $\phi_z$ les dérivées partielles du potentiel, évaluées au point indiqué. Comme $\mathbf v=-\nabla\phi$, il vient

$$\boxed{\partial_t\eta-\partial_x\eta\,\phi_x(x,\eta,t)=-\phi_z(x,\eta,t)}$$

### Q29

#### Solution

La dépendance verticale trouvée en Q27 donne

$$\phi_z(x,\eta,t)=e^{k\eta}\phi_z(x,0,t).$$

Pour $ka\ll1$, on a $e^{k\eta}=1+O(ka)$ et $\partial_x\eta=O(ka)$. Les deux dérivées spatiales de $\phi$ sont de l’ordre de $kb$. Le terme de transport et la correction due au déplacement de la surface sont donc plus petits d’un facteur $ka$. À l’ordre linéaire,

$$\boxed{\partial_t\eta=-\phi_z(x,0,t)}$$

### Q30

#### Solution

En posant $\vartheta=\omega t-kx$, la condition de Q29 devient

$$a\omega\sin\vartheta=kb\cos(\vartheta+\psi).$$

Pour $b>0$, l’identification impose $\cos\psi=0$ et $\sin\psi=-1$. On trouve $b=a\omega/k$ et $\psi=-\pi/2$ modulo $2\pi$, d’où

$$\boxed{\phi(x,z,t)=\frac{a\omega}{k}e^{kz}\sin(\omega t-kx)}$$

### Q31

#### Solution

Les composantes sont $v_x=a\omega e^{kz}\cos\vartheta$ et $v_z=-a\omega e^{kz}\sin\vartheta$. Elles sont déjà du premier ordre en $a$. Les évaluer au point fixe $M(x,z)$ au lieu de $P$ introduit donc une correction d’ordre supérieur. En intégrant les deux composantes et en choisissant $M$ comme position moyenne, il vient

$$\boxed{x_P=x+ae^{kz}\sin(\omega t-kx)}$$

$$\boxed{z_P=z+ae^{kz}\cos(\omega t-kx)}$$

La trajectoire linéaire est un **cercle de centre $M$ et de rayon $ae^{kz}$**. Au sommet, lorsque $\vartheta=0$ modulo $2\pi$, la vitesse est dirigée selon $+\mathbf e_x$.

Le parcours est donc **horaire** sur un tracé où $x$ augmente vers la droite et $z$ vers le haut.

### 2.1.2 — Approche énergétique

### Q32

#### Solution

Les deux composantes de vitesse étant en quadrature,

$$\|\mathbf v\|^2=a^2\omega^2e^{2kz}.$$

Il en résulte la densité volumique

$$e_c(z)=\frac{\rho a^2\omega^2}{2}e^{2kz}.$$

L’intégration verticale donne

$$E_c=\frac{\rho a^2\omega^2}{4k\lambda}\int_0^\lambda e^{2k\eta(x,t)}\,\mathrm dx.$$

Au premier ordre utile pour l’énergie, c’est-à-dire à l’ordre $a^2$, le facteur $e^{2k\eta}$ est remplacé par $1$. Ainsi

$$\boxed{\langle E_c\rangle=\frac{\rho a^2\omega^2}{4k}}$$

### Q33

#### Solution

Avec l’origine à $z=0$, l’énergie de l’élément est $\rho gz\,\mathrm dx\,\mathrm dy\,\mathrm dz$, soit $e_p(z)=\rho gz$. On soustrait l’énergie de la colonne au repos avant d’intégrer en profondeur. Par unité de surface horizontale, la différence vaut

$$\int_0^{\eta(x,t)}\rho gz\,\mathrm dz=\frac{\rho g}{2}\eta(x,t)^2.$$

Ce résultat est positif pour une élévation comme pour un creux. Comme $\langle\cos^2\vartheta\rangle=1/2$,

$$\boxed{\langle E_g\rangle=\frac{\rho ga^2}{4}}$$

### Q34

#### Solution

Les côtés tangents de l’élément d’interface sont $\mathrm dx\,\mathbf e_x+(\partial_x\eta)\mathrm dx\,\mathbf e_z$ et $\mathrm dy\,\mathbf e_y$. Ils sont orthogonaux. Leur produit de longueurs donne l’aire, dont on soustrait $\mathrm dx\,\mathrm dy$.

$$\boxed{\mathrm dS=\left(\sqrt{1+(\partial_x\eta)^2}-1\right)\mathrm dx\,\mathrm dy}$$

### Q35

#### Solution

Pour $ka\ll1$, la variation de surface rapportée à l’aire horizontale vaut $(\partial_x\eta)^2/2$ à l’ordre $a^2$. Ainsi

$$E_{\mathrm{cap}}=\frac{\gamma}{2}(\partial_x\eta)^2.$$

Avec $\partial_x\eta=ka\sin\vartheta$ et $\langle\sin^2\vartheta\rangle=1/2$,

$$\boxed{\langle E_{\mathrm{cap}}\rangle=\frac{\gamma k^2a^2}{4}}$$

### Q36

#### Solution

L’équipartition du mouvement harmonique impose

$$\frac{\rho\omega^2a^2}{4k}=\frac{\rho ga^2}{4}+\frac{\gamma k^2a^2}{4}.$$

Pour $a\ne0$, on obtient la branche de pulsation positive

$$\boxed{\omega(k)=\sqrt{gk+\frac{\gamma}{\rho}k^3}}$$

### Q37

#### Solution

On utilise le champ du premier ordre $v_x^{(1)}=a\omega e^{kz}\cos\vartheta$. Sa contribution intégrée de $-\infty$ à $0$ s’annule en moyenne temporelle. Dans le modèle d’une onde progressive périodique, sans courant moyen imposé, la correction à la vitesse eulérienne d’ordre deux ne contribue pas non plus en moyenne sur ce domaine fixe. En effet, le champ moyen est indépendant de $x$ et, par irrotationnalité, la composante horizontale moyenne est indépendante de $z$. Elle s’annule donc par la condition à grande profondeur.

La tranche comprise entre $0$ et $\eta$ contribue dès l’ordre $a^2$, à partir de $v_x^{(1)}(x,0,t)$. À cet ordre,

$$\langle\mathbf P\rangle=\rho\left\langle\eta\,v_x^{(1)}(x,0,t)\right\rangle\mathbf e_x.$$

Les deux facteurs oscillent en phase et la moyenne de leur produit vaut $a^2\omega/2$. Avec $c_\phi=\omega/k$,

$$\boxed{\langle\mathbf P\rangle=\frac{\rho c_\phi a^2 k}{2}\,\mathbf e_x}$$

### Q38

#### Solution

La grandeur $\mathcal J=\rho c_\phi a^2/2$ vérifie

$$\boxed{\mathcal J=\frac{\langle E_m\rangle}{\omega}}$$

C’est une **action par unité de surface**, d’unité $\mathrm{J\,s\,m^{-2}}$, soit $\mathrm{kg\,s^{-1}}$. En mécanique, le coefficient constant $b$ d’un frein à force proportionnelle à la vitesse, $\mathbf F=-b\mathbf v$, a exactement cette dimension.

Pour une surface $S$ donnée, c’est l’action $S\mathcal J$ qui a la dimension de la constante de Planck $h_{\mathrm P}$ ou de la constante réduite $\hbar$.

### 2.2 — Vagues en régime d’eau peu profonde

### 2.2.1 — Effet d’une bathymétrie variable. Cas unidimensionnel

### Q39

#### Solution

En eau peu profonde, $\omega=ck$ et la vitesse de groupe égale $c$. Le flux d’énergie moyen par unité de largeur vaut donc $cE$. Le contenu de la bande $[x,x+\mathrm dx]$ reste constant en régime stationnaire. En l’absence de dissipation, la puissance entrante égale la puissance sortante, d’où

$$\boxed{\frac{\mathrm d}{\mathrm dx}(cE)=0}$$

### Q40

#### Solution

Dans le domaine immergé $0<x<x_s$, où $x_s=h_0/\tan\beta$, la profondeur est $h(x)=h_0-x\tan\beta$. Puisque $c(x)=\sqrt{gh(x)}$ et que $f$ se conserve,

$$\boxed{\lambda(x)=\frac{\sqrt{g(h_0-x\tan\beta)}}{f}}$$

**Les crêtes se rapprochent en allant vers la plage.**

### Q41

#### Solution

Comme $E=\rho ga^2/2$, le bilan donne $c(x)a(x)^2=c(0)a_0^2$. En utilisant $c\propto\sqrt h$,

$$\boxed{a(x)=a_0\left(\frac{h_0}{h_0-x\tan\beta}\right)^{1/4}}$$

**L’amplitude croît avec $x$** dans le domaine de validité du modèle. Chaque unité de surface porte davantage d’énergie quand le transport de cette énergie ralentit.

### Q42

#### Solution

En approchant de $x_s$, le modèle donne

$$\frac{a(x)}{h(x)}=\frac{a_0}{h_0}\left(1-\frac{x}{x_s}\right)^{-5/4}.$$

**L’hypothèse $a\ll h$ finit par cesser d’être vérifiée**, ce qui rend les termes non linéaires importants. Le fond n’est plus non plus lentement variable à la limite du rivage, puisque $h/|h'|$ tend vers zéro plus vite que $\lambda$. En pratique, la houle se raidit, déferle et peut remonter sur la plage. Une grande partie de son énergie alimente la turbulence et finit par être dissipée en chaleur. Une fraction peut être réfléchie.

Pour construire le schéma à un instant donné, tracer la droite $z_f=-h_0+x\tan\beta$ jusqu’à sa rencontre avec la surface au repos. Dans le domaine linéaire, le profil à l’instant $t_0$ s’obtient en intégrant le nombre d’onde local pour calculer la phase, à une constante près.

$$\eta(x,t_0)\simeq a(x)\cos\!\left(\omega t_0-\int_0^x k(u)\,\mathrm du\right)$$

Tracer autour de $z=0$ les deux enveloppes $\pm a(x)$, jusqu’à l’approche du déferlement. Entre elles, placer des crêtes d’espacement décroissant, de hauteur croissante. Terminer par une crête qui se raidit puis par une zone de déferlement avant $x_s$.

### 2.2.2 — Effet d’une bathymétrie variable. Cas général

### Q43

#### Solution

À $x=0$, la partie spatiale de la phase dépend seulement de $y$. L’égalité des phases à une constante près, pour tout $y$ et tout $t$, impose une pulsation commune et la conservation de la composante tangentielle du vecteur d’onde.

$$\boxed{k_0\sin\alpha_0=k_1\sin\alpha_1}$$

Puisque $k_j=\omega/\sqrt{gh_j}$, les nombres d’onde et les angles vérifient les relations suivantes.

$$\frac{k_1}{k_0}=\sqrt{\frac{h_0}{h_1}}$$

$$\boxed{\sin\alpha_1=\sqrt{\frac{h_1}{h_0}}\sin\alpha_0}$$

Si $h_1<h_0$, le nombre d’onde augmente et la direction transmise se rapproche de la normale à la marche. L’incidence normale ne donne pas de déviation. C’est l’analogue de la **réfraction de Snell-Descartes** vers un milieu où la célérité est plus faible.

### Q44

#### Solution

Toutes les interfaces fictives, données par $x=\text{constante}$, ont pour direction tangentielle $\mathbf e_y$. Le raccord de phase impose à chacune d’elles l’égalité des composantes tangentielles des vecteurs d’onde. Ainsi, sur tout le rayon,

$$\boxed{k(x)\sin\alpha(x)=K}$$

Pour un rayon incident de nombre d’onde $k_0$ et d’angle $\alpha_0$, on a $K=k_0\sin\alpha_0$.

### Q45

#### Solution

Le vecteur $(1,y_R')$ est colinéaire à $\mathbf k$, donc

$$\frac{\mathrm dy_R}{\mathrm dx}=\frac{k\sin\alpha}{k\cos\alpha}.$$

Sur la branche où la propagation se fait vers les $x$ croissants, $k\cos\alpha$ est positif. Sa valeur est $\sqrt{k^2-K^2}$, d’où

$$\boxed{\frac{\mathrm dy_R}{\mathrm dx}=\frac{K}{\sqrt{k^2-K^2}}}$$

### Q46

#### Solution

Dans le plan $Oxz$, le fond est horizontal à la cote $-h_0$ pour $x<0$. Pour $0<x<x_b$, il remonte suivant la parabole

$$z_f(x)=-h_0\left(1-\frac{x}{x_b}\right)^2.$$

Elle passe par $(0,-h_0)$, est concave vers le bas et atteint la surface au repos en $(x_b,0)$ avec une tangente horizontale. Elle se raccorde au fond horizontal avec un changement de pente en $x=0$.

En notant $k_0=\omega/\sqrt{gh_0}$, le nombre d’onde dans le domaine immergé vaut $k(x)=k_0/(1-x/x_b)$. Le résultat de Q45 avec $K=k_0\sin\alpha_0$ donne

$$\boxed{\frac{\mathrm dy_R}{\mathrm dx}=\frac{(1-x/x_b)\sin\alpha_0}{\sqrt{1-(1-x/x_b)^2\sin^2\alpha_0}}}$$

### Q47

#### Solution

Comme $\mathrm d\eta=\mathrm dy_R/x_b$ et $\mathrm d\xi=-\mathrm dx/x_b$, la nouvelle pente est l’opposée de l’ancienne. La substitution $1-x/x_b=\xi$ donne

$$\boxed{\frac{\mathrm d\eta}{\mathrm d\xi}=-\frac{\xi\sin\alpha_0}{\sqrt{1-\xi^2\sin^2\alpha_0}}}$$

### Q48

#### Solution

Pour $s=\sin\alpha_0\ne0$, une primitive de la pente est $s^{-1}\sqrt{1-s^2\xi^2}$. En écrivant $C$ pour la constante d’intégration, on obtient

$$\eta-C=\frac{\sqrt{1-s^2\xi^2}}{s}.$$

Avec $y_c=x_b C$, l’équation s’écrit

$$\boxed{(x-x_b)^2+(y_R-y_c)^2=\frac{x_b^2}{\sin^2\alpha_0}}$$

Le centre est $(x_b,y_c)$ et le rayon vaut $x_b/|\sin\alpha_0|$, soit $x_b/\sin\alpha_0$ pour l’incidence positive du sujet. L’équation avant élévation au carré fixe l’arc. À incidence normale, Q45 donne directement un rayon rectiligne parallèle à $Ox$.

### Q49

#### Solution

Avec $s=1/2$, le rayon est $r=x_b/s=2{,}00\ \mathrm{km}$ et l’arc choisi en Q48 vérifie $y_R-y_c>0$. La condition $y_R(0)=0$ donne

$$y_c=-\sqrt{r^2-x_b^2}.$$

On trouve $y_c=-1{,}73\ \mathrm{km}$. La cote à l’arrivée sur la plage est

$$y_R(x_b)=r-\sqrt{r^2-x_b^2}.$$

Pour tracer le rayon dans le plan $Oxy$, placer le centre $(1{,}00\ \mathrm{km},-1{,}73\ \mathrm{km})$ et le point de départ $O$.

Pour $x<0$, tracer la droite passant par $O$ et inclinée à $30^\circ$ au-dessus de l’axe $Ox$.

La prolonger par l’arc situé au-dessus du centre, entre $O$ et le point de la droite $x=x_b$ de cote $268\ \mathrm m$.

La pente décroît de $\tan 30^\circ$ à $0$ et la tangente finale est suivant $+\mathbf e_x$.

```text
    y ↑                ·······● arrivée
      │          ····´        │
      │      ···´             │ rivage
      │  ···´                 │
──────O·´─────────────────────┼────→ x
    ╱ │                       │
  ╱   │                       ● centre
 rayon incident               x = x_b
```

### Q50

#### Solution

Quand $h$ tend vers zéro dans le modèle, $k=\omega/\sqrt{gh}$ augmente sans borne. Comme $k\sin\alpha=K$ reste fini, $\sin\alpha$ tend vers zéro. **La propagation devient normale au rivage et les fronts de vagues deviennent parallèles à la plage.** La tendance est valable tant que la propagation locale en eau peu profonde dans un fond lentement variable est applicable.

### Q51

#### Solution

La photographie de la figure 6 n’est pas restituée dans l’extraction texte. Sur le PDF local, les crêtes visibles au large sont obliques au rivage. Près de la côte, elles s’incurvent et s’orientent sensiblement parallèlement au bord. C’est la réfraction prévue par Q50 quand la célérité diminue en eau moins profonde. Les lignes d’écume proches du rivage signalent le déferlement, compatible avec la croissance du rapport $a/h$ étudiée en Q42. La comparaison est qualitative.

### Q52

#### Solution

Dans le plan horizontal, tracer deux cercles concentriques de rayons $R_b$ pour le rivage et $R$ pour le début de la pente sous-marine. Les isobathes intermédiaires sont également des cercles, et $c$ décroît vers l’intérieur de la couronne. À gauche de la couronne, dessiner des fronts incidents rectilignes, parallèles à $Oy$, qui se déplacent vers $+\mathbf e_x$.

Lorsqu’un front arrive sur la pente, sa partie centrale y entre d’abord et prend du retard sur ses extrémités. Vu de dessus, le milieu du front est alors en retrait vers l’amont. Prolonger le front par des arcs qui se courbent autour de la partie de l’île tournée vers l’arrivée des vagues.

Pour préciser leur orientation, on peut découper la pente en couronnes de profondeur constante. Sur un segment de rayon rectiligne, la distance de sa droite au centre de l’île vaut $r|\sin\alpha|$, où $\alpha$ est l’angle avec la direction radiale. Dans une couronne, $k$ est constant.

À la traversée d’un cercle, $r$ est le même des deux côtés et $k\sin\alpha$ se conserve par raccord de phase. Ainsi $rk|\sin\alpha|$ reste constant le long du rayon. Comme $r$ tend vers $R_b$ et que $k$ croît, les rayons qui atteignent le voisinage de la côte deviennent presque radiaux.

Tracer les fronts presque concentriques au cercle de rayon $R_b$, avec des crêtes plus rapprochées du côté peu profond. Le dessin est symétrique par rapport à l’axe d’incidence qui passe par le centre de l’île.

### Q53

#### Solution

Lorsque $R$ n’est plus grand devant $\lambda$, l’approximation locale par des rayons devient insuffisante. Il faut tenir compte de la **diffraction** par l’île et les variations de profondeur. Les fronts diffractés s’étendent dans son sillage et y donnent un champ ondulatoire, y compris dans les régions que les rayons incidents directs n’atteignent pas.

## Partie III — Interactions non-linéaires entre ondes

### 3.1 — Addition de fréquences en optique non-linéaire

### Q54

#### Solution

Le champ est polarisé selon $\vec e_y$ et dépend de $x$ et $t$. Sa divergence est nulle. Le double rotationnel obtenu à partir de Maxwell-Faraday et de Maxwell-Ampère donne alors

$$\Delta\vec E=\frac{1}{c^2}\partial_t^2\vec E+\mu_0\partial_t\vec j.$$

En projetant sur $\vec e_y$ puis en introduisant le courant de polarisation donné dans l’énoncé, on trouve

$$\boxed{\partial_x^2E-\frac{n^2(\omega)}{c^2}\partial_t^2E=\frac{\chi}{c^2}\partial_t^2(E^2).}$$

Dans le terme linéaire d’un champ polychromatique, l’indice $n(\omega)$ s’applique à chaque composante à sa propre pulsation.

### Q55

#### Solution

La propagation linéaire impose $k_p=n(\omega_p)\omega_p/c$. En posant $\phi_p=\omega_pt-k_px$ et en insérant l’écriture complexe de l’énoncé, on obtient, pour les indices $p$ et $q$ compris entre 1 et 3,

$$\sum_p\left(A_p''-2ik_pA_p'\right)e^{i\phi_p}=-\frac{\chi}{c^2}\sum_p\sum_q(\omega_p+\omega_q)^2A_pA_q e^{i(\phi_p+\phi_q)}.$$

Les termes linéaires en $A_p$ se compensent grâce à la dispersion linéaire. Le carré crée notamment des composantes de pulsation $2\omega_1$ et $2\omega_2$. Pour le champ réel, des composantes aux pulsations différences apparaissent également. **L’ensemble des trois ondes n’est pas fermé.**

La projection sur leurs pulsations est une troncature perturbative. Si $\ell_A$ désigne l’échelle spatiale de l’enveloppe, le rapport des ordres de grandeur de $A_p''$ et $2k_pA_p'$ est $1/(2k_p\ell_A)$. Il est petit lorsque $\ell_A\gg\lambda_p$.

### Q56

#### Solution

Dans le carré complexe de l’énoncé, le terme à la pulsation somme est $2A_1A_2 e^{i(\phi_1+\phi_2)}$. En projetant Q55 sur cette pulsation, en négligeant $A_3''$ et en posant $\Delta k=k_1+k_2-k_3$, on obtient

$$-2ik_3A_3'=-\frac{2\chi\omega_3^2}{c^2}A_1A_2e^{-i\Delta kx}.$$

Il en résulte l’équation demandée

$$\boxed{A_3'=-\frac{i\chi\omega_3^2}{k_3c^2}A_1A_2e^{-i\Delta k x}.}$$

L’égalité des pulsations $\omega_3=\omega_1+\omega_2$ donnerait automatiquement $\Delta k=0$ dans un milieu non dispersif. **Dans le milieu dispersif, les trois indices dépendent de leurs pulsations** et les nombres d’onde ne s’additionnent généralement pas. Si $n$ est strictement croissant, les deux indices incidents sont inférieurs à $n(\omega_3)$ et $\Delta k<0$. Un indice strictement décroissant donne le signe inverse.

### Q57

#### Solution

On traite $A_1$ et $A_2$ comme constants. En intégrant Q56 entre $0$ et $L$, on trouve

$$\boxed{A_3(L)=-\frac{i\chi\omega_3^2}{k_3c^2}A_1A_2L\,e^{-i\Delta kL/2}\operatorname{sinc}\!\left(\frac{\Delta kL}{2}\right).}$$

La fonction $\operatorname{sinc}(u)$ désigne $\sin u/u$ et se prolonge par $1$ à l’origine. Pour $\Delta k\ne0$, l’expression équivaut à

$$A_3(L)=\frac{\chi\omega_3^2}{k_3c^2}A_1A_2\frac{e^{-i\Delta kL}-1}{\Delta k}.$$

### Q58

#### Solution

On note $n_p=n(\omega_p)$. À l’ordre de l’enveloppe lente, le champ magnétique de l’onde $p$ est dirigé selon $\vec e_z$, avec une amplitude complexe $n_p A_p/c$ en phase avec le champ électrique. L’intensité est la moyenne de la composante suivant $\vec e_x$ du vecteur de Poynting. La moyenne du carré du champ réel vaut $|A_p|^2/2$, ce qui donne

$$\boxed{I_p=\frac12n_p\varepsilon_0c\,A_pA_p^*.}$$

Pour $\Delta k\ne 0$, le module carré de $e^{-i\Delta k L}-1$ vaut $2-2\cos(\Delta kL)$. Par l’identité trigonométrique donnée,

$$A_3A_3^*=\frac{4\chi^2\omega_3^4}{k_3^2c^4}|A_1|^2|A_2|^2\frac{\sin^2(\Delta kL/2)}{(\Delta k)^2}.$$

En remplaçant les modules des amplitudes incidentes par leurs intensités et en utilisant $k_3=n_3\omega_3/c$, on obtient, y compris à l’accord de phase par continuité,

$$\boxed{I_3(L)=\frac{2\chi^2\omega_3^2}{n_1n_2n_3\varepsilon_0c^3}\,I_1 I_2 L^2\operatorname{sinc}^2\!\left(\frac{\Delta k L}{2}\right).}$$

### Q59

#### Solution

À $L$ et préfacteur fixés, la courbe en fonction de $\Delta k$ est **paire**. Le lobe central culmine à $\Delta k=0$ et s’étend de $-2\pi/L$ à $2\pi/L$. Les lobes secondaires décroissent de part et d’autre sous une enveloppe en $1/(\Delta k)^2$.

Les zéros successifs correspondent aux valeurs suivantes, pour tout entier $m$ non nul.

$$\boxed{\Delta k=\frac{2m\pi}{L}.}$$

Repères du tracé, avec $I_{3,0}$ l’intensité obtenue pour $\Delta k=0$ au même $L$.

| $\lvert\Delta k\rvert L/(2\pi)$ | $I_3/I_{3,0}$ |
| --- | --- |
| $0$ | $1$ |
| $1/2$ | $4/\pi^2$ |
| $1$ | $0$ |
| $3/2$ | $4/(9\pi^2)$ |
| $2$ | $0$ |

La diffraction de Fraunhofer par une fente rectiligne uniforme donne une répartition analogue.

### Q60

#### Solution

Pour un désaccord fixé non nul, $I_3$ est proportionnelle à $\sin^2(|\Delta k|L/2)$. **Le tracé part de zéro, monte à un premier maximum, revient à zéro, puis reproduit le même motif** avec une période $2\pi/|\Delta k|$. Les maxima ont tous la même hauteur et se situent aux longueurs suivantes, pour $m$ entier naturel.

$$\boxed{L=\frac{(2m+1)\pi}{|\Delta k|}.}$$

Les minima nuls se situent à $L=2m\pi/|\Delta k|$.

| $\vert \Delta k\vert L/\pi$ | $0$ | $1$ | $2$ | $3$ | $4$ |
| --- | --- | --- | --- | --- | --- |
| $I_3/I_{3,\max}$ | $0$ | $1$ | $0$ | $1$ | $0$ |

### Q61

#### Solution

Les longueurs d’onde $\lambda_p$ sont définies dans le vide. La somme des fréquences impose

$$\lambda_3^{-1}=\lambda_1^{-1}+\lambda_2^{-1}.$$

On obtient $\lambda_3=495\ \mathrm{nm}$ à trois chiffres significatifs. Les nombres d’onde dans le matériau sont calculés par

$$k_p=\frac{2\pi}{\lambda_p}\left(B+\frac{C}{\lambda_p^2}\right).$$

| Onde $p$ | $n_p-B$ | $k_p$ en $\mathrm{m^{-1}}$ |
| --- | --- | --- |
| 1 | $2{,}96\times10^{-3}$ | $7{,}26\times10^6$ |
| 2 | $7{,}81\times10^{-3}$ | $1{,}18\times10^7$ |
| 3 | $2{,}04\times10^{-2}$ | $1{,}93\times10^7$ |

Les termes proportionnels à $B$ s’annulent exactement dans la différence. On calcule donc, avec les valeurs de $n_p-B$ du tableau et les longueurs d’onde avant arrondi,

$$\Delta k=2\pi\left(\frac{n_1-B}{\lambda_1}+\frac{n_2-B}{\lambda_2}-\frac{n_3-B}{\lambda_3}\right).$$

$$\boxed{\Delta k=-1{,}83\times10^5\ \mathrm{m^{-1}}.}$$

À longueur fixée, le rapport est majoré par sa valeur à l’accord de phase. Avec $L=1{,}00\ \mathrm{mm}$ et le préfacteur des données, cette borne vaut

$$M_0=\frac{2\chi^2\omega_3^2 L^2}{n_1n_2n_3\varepsilon_0c^3}.$$

$$\boxed{M_0=1{,}72\times10^{-12}\ \mathrm{m^2\,W^{-1}}.}$$

Les faisceaux spécifiés sont désaccordés. L’inégalité $\sin^2(\Delta kL/2)\le1$ donne la borne d’enveloppe suivante.

$$M_{\text{dés}}=\frac{8\chi^2\omega_3^2}{n_1n_2n_3\varepsilon_0c^3(\Delta k)^2}.$$

$$M_{\text{dés}}=2{,}06\times10^{-16}\ \mathrm{m^2\,W^{-1}}.$$

À cette longueur, la valeur nominale du rapport obtenue en gardant les nombres d’onde non arrondis issus du tableau des indices est $4{,}39\times10^{-17}\ \mathrm{m^2\,W^{-1}}$. Elle est sensible à la précision de $\Delta kL$, dont la demi-valeur absolue est voisine de $91{,}6$.

On pose $I_\mathrm{g}=\sqrt{I_1I_2}$ et $F=I_3/(I_1I_2)$. Le critère demandé s’écrit $F I_\mathrm{g}\ll1$. En notant $M$ l’une des deux bornes, on a $I_3/I_\mathrm{g}\le M I_\mathrm{g}$. Une condition suffisante est donc $I_\mathrm{g}\ll 1/M$. Même à l’accord, elle est satisfaite pour

$$\boxed{\sqrt{I_1I_2}\ll 5{,}80\times10^{11}\ \mathrm{W\,m^{-2}}.}$$

Avec le désaccord imposé, l’inverse de la borne d’enveloppe atteint $4{,}86\times10^{15}\ \mathrm{W\,m^{-2}}$. Le désaccord rend la conversion particulièrement faible. Pour des faisceaux d’intensités très différentes, vérifier aussi $I_3\ll\min(I_1,I_2)$ si l’on veut garantir la faible conversion par rapport à chacun des deux faisceaux.

### 3.2 — Interactions résonantes à trois ondes des vagues

### Q62

#### Solution

On place les vecteurs $\vec k_1=\overrightarrow{OA}$ et $\vec k_2=\overrightarrow{OC}$ à la même origine $O$ et on complète leur parallélogramme $OABC$. La diagonale $\overrightarrow{OB}$ donne $\vec k_3$. Elle se trouve entre les directions des deux ondes incidentes, plus proche de celle du vecteur de plus grande norme si les directions sont distinctes et non opposées. Les fronts de l’onde 3 sont perpendiculaires à cette diagonale.

```text
    C──────────B
   ╱        ╱ ╱
  ╱      ╱   ╱
 ╱   ╱      ╱
O──────────A
```

Posons $\mathcal A_p=\rho c_{\varphi,p}a_p^2/2$, l’action moyenne de l’onde $p$ par unité de surface. Les résultats de Q37 et Q38 donnent

$$\langle\vec P_p\rangle=\mathcal A_p\vec k_p.$$

$$\langle E_{m,p}\rangle=\mathcal A_p\omega_p.$$

La conservation de l’énergie et de la quantité de mouvement est donc compatible avec la perte d’une même quantité d’action par chacune des ondes 1 et 2 et le gain de cette quantité par l’onde 3. La perte totale des deux premières compense le gain de la troisième, pondérée par $\omega_p$ pour l’énergie et $\vec k_p$ pour la quantité de mouvement. Une faible viscosité permet aux ondes de rester présentes assez longtemps et sur une distance suffisante pour que le transfert résonant s’accumule.

**En optique, l’interprétation correspondante est la conversion d’un photon de chaque pompe en un photon à la fréquence somme.** Les relations de résonance expriment l’addition des énergies $\hbar\omega_p$ et celle des quantités de mouvement associées aux vecteurs d’onde $\hbar\vec k_p$.

### Q63

#### Solution

Les pics à $15$ et $18\ \mathrm{Hz}$ correspondent aux excitations. Ceux à $30$ et $36\ \mathrm{Hz}$ sont leurs deuxièmes harmoniques. Le pic à $33\ \mathrm{Hz}$ est à $f_1+f_2$, la fréquence que la non-linéarité quadratique peut engendrer.

Les pics à $48$ et $51\ \mathrm{Hz}$ correspondent à $2f_1+f_2$ et $f_1+2f_2$. Ils peuvent provenir du mélange d’une fondamentale avec l’harmonique de l’autre onde, ou d’interactions successives.

**Le pic à $50\ \mathrm{Hz}$ est vraisemblablement un parasite électrique du secteur** capté par la chaîne de mesure.

### Q64

#### Solution

On pose $k_c=\sqrt{\rho g/\gamma}$. Dans le régime capillaire, la dispersion devient

$$\omega=\sqrt{\frac{\gamma}{\rho}}\,k^{3/2}.$$

Ainsi, $k\gg k_c$ se traduit dans la loi capillaire par $f\gg f_c^\mathrm{cap}$, avec

$$f_c^\mathrm{cap}=\frac{1}{2\pi}\sqrt{\frac{\gamma}{\rho}}\, k_c^{3/2}.$$

$$\boxed{f_c^\mathrm{cap}=9{,}58\ \mathrm{Hz}.}$$

C’est une échelle de fréquence. Au point exact où les deux contributions sont égales dans la loi complète, la fréquence vaut $\sqrt{2}f_c^\mathrm{cap}$, soit $13{,}5\ \mathrm{Hz}$. Les nombres d’onde capillaires se calculent par

$$k_p=\left(\frac{\rho}{\gamma}(2\pi f_p)^2\right)^{1/3}.$$

Pour les fréquences du tracé demandé à la Q65, on obtient

| $f_p$ en $\mathrm{Hz}$ | $60$ | $70$ | $130$ |
| --- | --- | --- | --- |
| $k_p$ en $\mathrm{m^{-1}}$ | $1{,}25\times10^3$ | $1{,}39\times10^3$ | $2{,}10\times10^3$ |

Appliquée formellement aux fréquences $15$, $18$ et $33\ \mathrm{Hz}$ de la figure 9, la même formule donne respectivement $498$, $562$ et $842\ \mathrm{m^{-1}}$. Pour ces fréquences plus proches du seuil, la dispersion complète est préférable.

### Q65

#### Solution

Dans le plan $(k_x,k_y)$, on fixe $O$ à l’origine et on place $A=(k_1,0)$. L’extrémité $B$ de la résultante est sur le cercle de centre $O$ et de rayon $k_3$.

Pour que $\overrightarrow{AB}$ représente $\vec k_2$, le point $B$ doit aussi appartenir au cercle de centre $A$ et de rayon $k_2$.

Le triangle ci-dessous représente la construction pour l’intersection supérieure, avec les flèches orientées de $O$ vers $A$, de $A$ vers $B$ et de $O$ vers $B$.

```text
 k_y
  ↑                            B
  │                       ╱   ╱
  │                  k₃ ╱   ╱ k₂
  │                   ╱   ╱
  O───────── k₁ ────────A──────────→ k_x
```

Les fréquences fixent les trois rayons par la dispersion. Avec les valeurs de Q64, on a $|k_1-k_2|<k_3<k_1+k_2$. **Les deux intersections symétriques correspondent au même angle non orienté** entre $\overrightarrow{OA}$ et $\overrightarrow{AB}$. Sur le dessin, l’angle $\alpha$ est mesuré depuis la direction $+k_x$ jusqu’à la flèche $A\to B$.

### Q66

#### Solution

En développant le carré de la norme de $\vec k_1+\vec k_2$, on trouve

$$\boxed{\cos\alpha=\frac{k_3^2-k_1^2-k_2^2}{2k_1k_2}.}$$

La loi capillaire donne $\cos\alpha=0{,}260$ pour les fréquences de Q65, soit

$$\boxed{\alpha=75{,}0^\circ.}$$

### Q67

#### Solution

Dans la limite gravitaire, $\omega^2=gk$. On utilise donc

$$k_p=\frac{(2\pi f_p)^2}{g}.$$

| $f_p$ en $\mathrm{Hz}$ | $1$ | $2$ | $3$ |
| --- | --- | --- | --- |
| $k_p$ en $\mathrm{m^{-1}}$ | $4{,}02$ | $16{,}1$ | $36{,}2$ |

Le plus grand nombre d’onde est inférieur d’environ un facteur dix à $k_c=369\ \mathrm{m^{-1}}$. Le terme capillaire est donc faible pour ce triplet.

### Q68

#### Solution

Dans le plan $(k_x,k_y)$, on place à nouveau $A=(k_1,0)$.

Le point $D$ du cercle de centre $A$ et de rayon $k_2$ le plus éloigné de $O$ est sur le demi-axe $k_x$ positif.

Sa distance à $O$ vaut

$$k_1+k_2\simeq20{,}1\ \mathrm{m^{-1}}.$$

Le point $C$ du cercle de rayon $k_3$ sur ce demi-axe est plus à droite.

```text
  O────A────────────────D───────────────C─────→ k_x
       k₁               k₁ + k₂         k₃
```

Le cercle de centre $A$ est donc entièrement à l’intérieur du cercle de centre $O$. **Il n’y a aucun point d’intersection**, donc aucune configuration satisfaisant la condition vectorielle. En régime gravitaire, $k$ est proportionnel à $f^2$, ce qui explique que $k_3$ dépasse la somme $k_1+k_2$ lorsque les fréquences s’ajoutent.

### Q69

#### Solution

La résonance temporelle équivaut à

$$k_3^\beta=k_1^\beta+k_2^\beta.$$

Pour $k_1$ et $k_2$ strictement positifs et $\beta>0$, on a $k_3>\max(k_1,k_2)$. L’inégalité $k_3\ge|k_1-k_2|$ est donc automatique. Il reste la condition géométrique

$$\boxed{k_3\le k_1+k_2.}$$

Avec $u=k_1/(k_1+k_2)$, cette condition équivaut à

$$u^\beta+(1-u)^\beta\le 1.$$

Les deux bases sont strictement comprises entre 0 et 1. Leur puissance est inférieure à la base pour $\beta>1$, égale pour $\beta=1$ et supérieure pour $0<\beta<1$.

**Un triplet résonant est donc géométriquement possible si et seulement si $\boldsymbol{\beta\ge1}$.** Le cas $\beta=1$ impose des vecteurs colinéaires et de même sens. Le cas $\beta>1$ admet des directions non colinéaires.

Le résultat est cohérent avec les vagues capillaires ($\beta=3/2$) et gravitaires ($\beta=1/2$).

## Bilan

La pesanteur domine le rappel aux grandes longueurs d'onde et la capillarité aux petites longueurs d'onde. En eau profonde, leurs contributions à l'énergie potentielle établissent la dispersion gravito-capillaire. En eau peu profonde, le flux d'énergie règle l'amplitude et la composante tangentielle du vecteur d'onde règle la réfraction. Les interactions à trois ondes exigent une somme des pulsations et une somme vectorielle des nombres d'onde. En eau profonde, la loi capillaire permet de telles résonances, tandis que la loi gravitaire les exclut pour des fréquences positives.
