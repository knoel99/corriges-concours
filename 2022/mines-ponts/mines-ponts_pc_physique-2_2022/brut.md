# Mines-Ponts PC — Physique 2 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/f9bddad8a2d2d7070d32ac8ae4d7669e616fa401#diff-a9337c6e50cd386a144eee6390678f04e2146adf0f59a2ddcf4d69836ad17b28) |

## Présentation du sujet

L’épreuve, d’une durée de 4 h sans calculatrice, comporte 25 questions en trois parties indépendantes. La première compare les forces aérodynamiques et électrostatiques qui peuvent soulever une araignée. La deuxième étudie les fréquences propres d’une corde de soie, d’abord souple puis résistante à la flexion. La troisième détermine, par deux méthodes, quelles perturbations d’un film d’eau conduisent à la formation d’un chapelet de gouttes.

## Partie I — Des araignées volantes

### Q1
#### Solution

On prend la taille indiquée pour diamètre $d$ de la sphère et une masse volumique de l’ordre de celle de l’eau. La masse estimée est

$$m_g\simeq \rho_e\frac{\pi d^3}{6}.$$

Pour $d=2\,\mathrm{mm}$, on trouve **$4\,\mathrm{mg}$** ; pour $d=7\,\mathrm{mm}$, **$2\times10^2\,\mathrm{mg}$**. Le poids des plus petites araignées est ainsi de l’ordre de $4\times10^{-5}\,\mathrm N$.

### Q2
#### Solution

On oriente l’axe vertical vers le haut. Sur une petite boîte de Gauss de section $S$ à cheval sur la surface du sol, le flux vaut $-E_0 S$ par la face supérieure et zéro par la face intérieure au conducteur. Le flux latéral est négligeable lorsque la hauteur tend vers zéro. La boîte enferme la charge $\sigma S$, d’où

$$\boxed{\sigma=-\varepsilon_0 E_0\simeq-1\times10^{-9}\,\mathrm{C\,m^{-2}}.}$$

Dans le modèle du condensateur plan vide de charge entre ses armatures, le champ serait uniforme sur toute la hauteur. L’ionosphère serait à un potentiel supérieur à celui du sol de

$$V(z_0)-V(0)=E_0z_0\simeq 7\times10^6\,\mathrm V.$$

Cette valeur est vingt fois plus grande que les $360\,\mathrm{kV}$ mesurés. Le champ vertical moyen en module déduit de la tension n’est que de $6\,\mathrm{V\,m^{-1}}$. **La valeur du champ au sol ne peut pas être extrapolée uniformément jusqu’à l’ionosphère.**

### Q3
#### Solution

Le nombre de Reynolds compare le terme d’inertie convective au terme visqueux de l’équation du mouvement. Au voisinage du fil, l’adhérence freine l’air à sa surface et crée des variations de vitesse dans la direction radiale. On choisit donc la dimension transversale du fil, son diamètre $d_f=2r$, comme échelle locale.

En estimant la masse volumique de l’air par $\rho_a=P M_a/(R T_{\rm air})$ dans les conditions ambiantes usuelles, on obtient

$$\boxed{\mathrm{Re}_{d_f}=\frac{\rho_a U(2r)}{\eta_a}\sim 10^{-2}.}$$

L’échelle du diamètre est donc dominée par la viscosité. Le nombre formé sur $L$, de l’ordre de $6\times10^3$, caractérise une échelle différente, celle du développement sur toute la longueur du fil.

### Q4
#### Solution

La traînée axiale dépend de la vitesse relative $U$, de $r$, de $L$, de $\eta_a$ et, en général, de $\rho_a$.

Dans une description purement visqueuse, elle est proportionnelle à $\eta_a U L$, avec un facteur sans dimension dépendant de l’élancement $L/r$.

Si les forces ascendantes s’ajoutent, il faut $N F_{\rm air}\gtrsim m_g g$. Pour les plus petites araignées et $F_{\rm air}\sim10^{-6}\,\mathrm N$ par fil,

$$\boxed{N\sim\frac{m_{g,\min}g}{F_{\rm air}}\sim 4\times10^1.}$$

Quelques dizaines de fils peuvent donc, en ordre de grandeur, soulever les plus petites araignées. Ce nombre est déjà voisin des nombres élevés observés ; le même courant ne suffit pas pour les plus grosses avec autant de fils.

### Q5
#### Solution

Le cercle des extrémités a pour rayon $R_f=L\sin\alpha$. Pour $1\le k<n$, l’angle au centre entre la charge de référence et la charge d’indice $k$ vaut $\pi k/n$. La hauteur issue du centre partage cet angle et la corde en deux. La distance cherchée vaut donc $d_k=2R_f\sin(\pi k/(2n))$.

En isolant la charge diamétralement opposée et en groupant les indices $k$ et $2n-k$, on trouve

$$G(n)=1+2\sum_{k=1}^{n-1}\frac{1}{\sin(\pi k/(2n))}.$$

Le changement $k\mapsto n-k$ transforme l’une des deux sommes identiques en la somme des inverses des cosinus de l’énoncé. En additionnant les potentiels de Coulomb $q/(4\pi\varepsilon_0 d_k)$, on obtient

$$\boxed{V=\frac{qG(n)}{8\pi\varepsilon_0 L\sin\alpha}.}$$

Ainsi **$p=8$**. L’énergie des paires est la moitié de la somme des $qV$ :

$$\boxed{U_{\rm int}=\frac{nq^2G(n)}{8\pi\varepsilon_0 L\sin\alpha}.}$$

En l’absence de champ extérieur, le minimum est atteint pour $\sin\alpha=1$. **L’éventail est plan et horizontal**, ses extrémités formant un polygone régulier de rayon $L$.

### Q6
#### Solution

Posons $C=nq^2G(n)/(8\pi\varepsilon_0 L)$. Les $2n$ masses $m$ se déplacent chacune à la vitesse $(L/2)|\dot\alpha|$. L’énergie mécanique est

$$E_m=\frac12 I\dot\alpha^2+\frac{C}{\sin\alpha},$$

avec $I=2nm(L/2)^2$. Sa conservation donne $I\ddot\alpha=C\cos\alpha/\sin^2\alpha$, soit

$$\boxed{\ddot\alpha-\frac{q^2 G(n)}{4\pi\varepsilon_0 m L^3}\frac{\cos\alpha}{\sin^2\alpha}=0.}$$

En posant $u=\alpha-\pi/2$, on obtient au premier ordre $\ddot u+(C/I)u=0$. L’équilibre est **stable** et la période des petites oscillations vaut

$$\boxed{T=2\pi\sqrt{\frac{4\pi\varepsilon_0 mL^3}{q^2G(n)}}.}$$

### Q7
#### Solution

Le champ terrestre est dirigé vers le bas ; son potentiel, pris nul en $S$, vaut $E_0z$ à l’altitude $z$ au-dessus de $S$. Chaque charge se trouve à $z=L\cos\alpha$. L’énergie totale est

$$\boxed{U(\alpha)=\frac{C}{\sin\alpha}+2nqE_0L\cos\alpha.}$$

L’équilibre intérieur de l’éventail dirigé vers le haut vérifie $U'(\alpha)=0$, soit

$$\boxed{\frac{\sin^3\alpha}{\cos\alpha}=-\frac{qG(n)}{16\pi\varepsilon_0 E_0 L^2}.}$$

Il faut donc $q<0$. Le membre de gauche croît de zéro à l’infini sur $]0,\pi/2[$. Quand $n$ augmente, chacun des termes déjà présents dans la somme de Q5 augmente et un terme positif s’ajoute.

**L’ouverture augmente avec $|q|$ et avec $n$ à charge par fil fixée. Elle diminue avec $L$ et avec $E_0$.**

Avec les données relatives aux six fils :

$$q=-\frac{16\pi\varepsilon_0 E_0L^2}{G(3)}\frac{\sin^3(30^\circ)}{\cos(30^\circ)}.$$

On obtient **$q\simeq-1\times10^{-9}\,\mathrm C$ par fil**.

### Q8
#### Solution

Les répulsions entre charges sont internes à l’ensemble araignée-fils. Dans le champ uniforme, chaque charge contribue à la résultante extérieure pour une force de module

$$\boxed{F_1=|q|E_0\simeq 1\times10^{-7}\,\mathrm N,}$$

dirigée vers le haut pour $q<0$. Pour $N$ fils, la force vaut $NF_1$, soit environ $7\times10^{-7}\,\mathrm N$ pour six charges de $1\,\mathrm{nC}$ en module. Le nombre requis pour le décollage par la seule force électrique est de l’ordre de

$$N\sim\frac{m_{g,\min}g}{|q|E_0}.$$

Il faut **quelques centaines de fils**, et non quelques dizaines. Le champ de beau temps au niveau d’un sol plat ne suffit donc pas dans ces conditions.

### Q9
#### Solution

Un conducteur est équipotentiel. Près d’une pointe exposée, de faible rayon de courbure, la densité de charge de surface est élevée en valeur absolue. Le champ, normal à la surface et de module $|\sigma|/\varepsilon_0$ juste à l’extérieur, est donc **localement renforcé**. Une araignée placée sur une saillie peut ainsi bénéficier d’un champ supérieur à celui qui règne sur un sol plat.

## Partie II — Produire de la musique avec des fils d’araignée

### Q10
#### Solution

En notant $z_x=\partial z/\partial x$ et en orientant la tangente dans le sens des $x$ croissants, la géométrie donne

$$
\begin{aligned}
ds&=\sqrt{1+z_x^2}\,dx,\\
\cos\alpha&=\frac{1}{\sqrt{1+z_x^2}},\\
\sin\alpha&=\frac{z_x}{\sqrt{1+z_x^2}}.
\end{aligned}
$$

L’accélération longitudinale est nulle : $T_x(x+dx,t)-T_x(x,t)=0$. Donc $\partial_xT_x=0$. Comme $T=T_x/\cos\alpha$, **la norme de la tension est uniforme en $x$ au premier ordre**. Elle est prise égale à la tension constante de repos : la variation de longueur due au mouvement transversal est du second ordre en pente.

### Q11
#### Solution

La tension est tangente au fil, donc $T_z=T_x z_x$. Au premier ordre, la masse de la portion est $\mu\,dx$ et la résultante transverse vaut $\partial_x T_z\,dx$. Il vient $\mu z_{tt}=Tz_{xx}$, d’où

$$\boxed{z_{tt}-c^2z_{xx}=0.}$$

La grandeur **$c=\sqrt{T/\mu}$ est la célérité des ondes transversales** sur le fil souple.

### Q12
#### Solution

Pour $z=f(x-ct)+g(x+ct)$, avec $f$ et $g$ deux fois dérivables,

$$
\begin{aligned}
z_{xx}&=f''(x-ct)+g''(x+ct),\\
z_{tt}&=c^2\big[f''(x-ct)+g''(x+ct)\big].
\end{aligned}
$$

L’équation de propagation est vérifiée. **Le profil $f$ se déplace sans déformation vers les $x$ croissants et le profil $g$ vers les $x$ décroissants**, à la même célérité $c$.

### Q13
#### Solution

Les extrémités fixes imposent $z(0,t)=z(\ell,t)=0$ à tout instant. La première condition donne $A+B=0$. La seconde impose, pour une vibration non nulle, $\sin(k\ell)=0$. Comme $\omega=ck$,

$$\boxed{\omega_n=\frac{n\pi c}{\ell}}$$

L’indice $n$ est un entier strictement positif.

Le déplacement réel est proportionnel à $\sin(n\pi x/\ell)\cos(\omega_n t+\varphi)$. C’est une **onde stationnaire**, superposition de deux ondes de même amplitude se propageant en sens contraires ; ses nœuds sont fixes.

### Q14
#### Solution

La fondamentale a pour fréquence $f_1=c/(2\ell)$, d’où

$$\boxed{T=\mu(2\ell f_1)^2.}$$

Avec $\ell=\frac13\,\mathrm m$ et $f_1=300\,\mathrm{Hz}$, la célérité vaut $2\times10^2\,\mathrm{m\,s^{-1}}$. La masse linéique vaut $\mu=5\times10^{-7}\,\mathrm{kg\,m^{-1}}$, d’où **$T=2\times10^{-2}\,\mathrm N$**. Cette tension est très inférieure à $T_e\sim10\,\mathrm N$. **La corde fonctionne dans son régime élastique.**

### Q15
#### Solution

Posons $J_b=E\pi a^4/4$, la rigidité de flexion. La substitution d’une onde sinusoïdale dans l’équation donne $\mu\omega^2=Tk^2+J_b k^4$. La branche propagative de nombre d’onde positif vérifie

$$\boxed{k=\sqrt{\frac{\sqrt{T^2+4J_b\mu\omega^2}-T}{2J_b}}.}$$

Pour les modes sinusoïdaux demandés, $k_n=n\pi/\ell$ reste imposé par les nœuds d’extrémité. Ainsi,

$$\boxed{f_n=\frac{nc}{2\ell}\sqrt{1+Bn^2},}$$

avec

$$\boxed{B=\frac{E\pi^3 a^4}{4T\ell^2}.}$$

À $T$ et $\ell$ fixées, le rapport $B_{\rm soie}/B_{\rm classique}$ vaut $(6{,}0/2{,}5)(350/400)^4$, soit une augmentation d’environ $40\,\%$. **Le spectre de la corde de soie est plus inharmonique** : ses partiels aigus sont plus décalés vers le haut par rapport aux multiples de sa propre fondamentale. Cette relation ne détermine pas leurs amplitudes.

## Partie III — Chapelet de gouttes d’eau sur une toile d’araignée

### III.A — Approche statique

### Q16
#### Solution

Sur une longueur d’onde $\lambda$, le volume initial de liquide est

$$\boxed{V=\pi\lambda(R_0^2-a^2).}$$

Posons $R_m=a+h_m$. Dans l’état modulé, la moyenne du cosinus sur une période est nulle et celle de son carré vaut $1/2$. Le volume modulé est donc

$$
\begin{aligned}
V_{\mathrm{mod}}&=\pi\int_0^\lambda\big[(R_m+\epsilon\cos(kz))^2-a^2\big]\,dz\\
&=\pi\lambda\left(R_m^2+\frac{\epsilon^2}{2}-a^2\right).
\end{aligned}
$$

La conservation du volume donne

$$R_m^2+\frac{\epsilon^2}{2}=R_0^2.$$

En prenant la racine positive puis en développant pour $\epsilon\ll R_0$, ce qu’assure $\epsilon\ll h_0$, on trouve

$$\boxed{h_m=h_0-\frac{\epsilon^2}{4R_0}+O\!\left(\frac{\epsilon^4}{R_0^3}\right).}$$

L’entier cherché est **$\chi=4$**. La périodicité permet d’ignorer les effets de bout lorsque $kL\gg1$.

### Q17
#### Solution

En notant $\gamma$ la tension superficielle eau-air, l’énergie initiale de l’interface libre vaut

$$\boxed{\mathcal E_0=2\pi\gamma R_0\lambda.}$$

Pour $R=R_m+\epsilon\cos(kz)$, l’énergie modulée est $2\pi\gamma\int_0^\lambda R\sqrt{1+R_z^2}\,dz$. À petite pente $k\epsilon\ll1$, le terme de pente apporte en moyenne $R_0 k^2\epsilon^2/4$ à l’intégrande $R\sqrt{1+R_z^2}$. La variation du rayon moyen apporte $-\epsilon^2/(4R_0)$. Ainsi,

$$\boxed{\Delta\mathcal E=\frac{2\pi\gamma\lambda\,\epsilon^2}{4R_0}\big(k^2R_0^2-1\big)+o(\epsilon^2).}$$

### Q18
#### Solution

À volume fixé, une perturbation qui diminue l’énergie de surface est favorisée. Par conséquent :

- **$kR_0<1$**, soit $\lambda>2\pi R_0$ : mode **instable** ;
- **$kR_0>1$**, soit $\lambda<2\pi R_0$ : mode **stable** ;
- **$kR_0=1$** : seuil, neutre à l’ordre quadratique étudié.

Un cylindre assez long pour admettre des perturbations de la première catégorie est donc instable.

### III.B — Approche dynamique

### Q19
#### Solution

L’axisymétrie exclut une dépendance en $\theta$. Pour un champ purement axial, l’incompressibilité impose $\partial_z v=0$ : il reste $v=v(r)$. L’écoulement est stationnaire et son accélération convective $v\partial_z v$ est nulle. Les projections transverses de l’équation de Navier-Stokes imposent $P=P(z)$. Sa projection axiale donne

$$\boxed{\frac{\eta}{r}\frac{d}{dr}\left(r\frac{dv}{dr}\right)-\frac{\partial P}{\partial z}=0.}$$

Le terme visqueux ne dépend que de $r$, le gradient de pression que de $z$. Leur valeur commune est donc **une constante algébrique $\beta=\partial_zP$**.

### Q20
#### Solution

Une première intégration avec $v'(R_0)=0$ donne

$$v'(r)=\frac{\beta}{2\eta}\left(r-\frac{R_0^2}{r}\right).$$

Une deuxième intégration, entre $a$ et $r$, tient compte de $v(a)=0$. Il vient

$$\boxed{v(r)=-\alpha\left[\left(\frac{R_0}{a}\right)^2\ln\frac{r}{a}+\frac12\left(1-\frac{r^2}{a^2}\right)\right],}$$

où **$\alpha=\beta a^2/(2\eta)$**.

### Q21
#### Solution

Posons $y=R_0/a=1+x$ et $u=r/a$. Le débit dans la direction des $z$ croissants est

$$Q=-2\pi a^2\alpha\int_1^y u\left[y^2\ln u+\frac{1-u^2}{2}\right]du.$$

L’intégrale vaut $(4y^4\ln y-3y^4+4y^2-1)/8$. En réintroduisant $h_0=ax$, on obtient

$$\boxed{Q=\frac{2\pi a h_0^3\beta}{3\eta}\,\xi(x),}$$

avec

$$\boxed{\xi(x)=\frac{3}{16x^3}\left[1+3(1+x)^4-4(1+x)^4\ln(1+x)-4(1+x)^2\right].}$$

Le crochet est équivalent à $-16x^3/3$ en zéro. On a bien $\xi(x)\to-1$ quand $x\to0^+$, et le débit est dirigé vers les pressions décroissantes.

### Q22
#### Solution

Avec $\gamma>0$, le gradient capillaire de la relation (5) s’écrit $P_z=-\gamma(h_z/a^2+h_{zzz})$. Le terme $h_m(t)$ ne contribue pas aux dérivées spatiales. On obtient

$$\boxed{P_z=\gamma k(a^{-2}-k^2)\epsilon(t)\sin(kz).}$$

Dans la loi de Q21, on remplace $\beta$ par le gradient local $P_z(z,t)$, en conservant le coefficient calculé pour l’épaisseur $h_0$. Ainsi,

$$\boxed{Q(z,t)=\frac{2\pi a h_0^3}{3\eta}\,\xi(h_0/a)\,\gamma k(a^{-2}-k^2)\epsilon(t)\sin(kz).}$$

Une variation du coefficient avec l’épaisseur locale contribuerait à l’ordre $\epsilon^2$, car le gradient est déjà d’ordre $\epsilon$.

### Q23
#### Solution

La section de liquide est $\mathcal A=\pi(R^2-a^2)$. L’accroissement de volume entre $z$ et $z+dz$ par unité de temps est le débit entrant moins le débit sortant, soit $-\partial_z Q\,dz$.

Ainsi $\partial_t\mathcal A+\partial_z Q=0$, c’est-à-dire

$$\boxed{\frac{\partial Q}{\partial z}=-2\pi R\frac{\partial R}{\partial t}.}$$

### Q24
#### Solution

Pour $h_0\ll a$, on a $\xi(h_0/a)\simeq-1$ et l’on remplace $R$ par $a$ dans le facteur de la relation de conservation. Au premier ordre, $R_t=\dot\epsilon\cos(kz)$.

En dérivant le débit de Q22 par rapport à $z$ puis en identifiant les coefficients de $\cos(kz)$, on trouve

$$\boxed{\dot\epsilon+\delta(a^2k^4-k^2)\epsilon=0,}$$

où

$$\boxed{\delta=\frac{\gamma h_0^3}{3\eta a^2}>0.}$$

Le taux de croissance exponentielle est $s(k)=\delta k^2(1-a^2k^2)$. **Les modes $0<ka<1$ croissent. Les modes $ka>1$ s’amortissent. Le mode $ka=1$ est neutre au premier ordre.** Le mode uniforme $k=0$ ne produit pas de chapelet et un changement uniforme d’épaisseur est exclu à volume fixé. Le seuil concorde avec Q18 puisque $R_0\simeq a$.

### Q25
#### Solution

La longueur d’onde $633\,\mathrm{nm}$ correspond au **rouge**. Le fil assimilé à un obstacle opaque et une fente de largeur $2a$ transmettent des portions complémentaires du faisceau. La somme de leurs champs redonne le faisceau sans obstacle. En diffraction lointaine, hors du faisceau direct, leurs champs sont donc opposés et leurs minima coïncident.

Le premier minimum de la fente vérifie $\sin\theta_1=\lambda_0/(2a)$. Aux petits angles, $\sin\theta_1\simeq b/(2D)$. Ainsi,

$$\boxed{a\simeq\frac{\lambda_0 D}{b}\simeq 1\times10^{-5}\,\mathrm m.}$$

Dans la limite du film mince, la longueur d’onde minimale des modulations instables a pour seuil

$$\lambda_c\simeq\frac{2\pi\lambda_0D}{b}\simeq 9\times10^{-5}\,\mathrm m.$$

**L’échelle axiale minimale de formation d’une goutte est donc de l’ordre de $10^{-4}\,\mathrm m$.** Dans le modèle sinusoïdal, la surépaisseur qui donne naissance à une goutte s’étend sur une demi-période, et deux surépaisseurs successives sont séparées d’une période. Le diamètre final dépend notamment du volume d’eau recueilli par la goutte.

## Bilan

Au sol, quelques dizaines de fils peuvent fournir une traînée comparable au poids des plus petites araignées ; il faudrait en revanche quelques centaines de charges de $1\,\mathrm{nC}$ pour les porter dans le seul champ de beau temps. Pour la corde, la tension fixe la célérité du modèle souple, tandis que la flexion écarte les partiels des multiples de la fondamentale. Enfin, le bilan d’aire à volume fixé et le bilan dynamique de débit prédisent le même seuil capillaire dans la limite du film mince : les modulations plus longues que la circonférence extérieure se développent.
