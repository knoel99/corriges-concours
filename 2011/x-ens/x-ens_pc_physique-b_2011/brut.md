# X-ENS PC — Physique B 2011 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L’épreuve « Activité optique » dure quatre heures, sans calculatrice. Après une introduction expérimentale, le modèle de Fresnel relie le pouvoir rotatoire à la différence des indices circulaires. Deux modèles microscopiques expliquent ensuite l’effet Faraday et l’activité optique naturelle. La dernière partie étudie un dispositif à prismes et une cavité optique. Les trente questions couvrent la polarisation, l’électromagnétisme, la mécanique sous contrainte et les interférences.

## Partie I — Introduction

### QI.1

#### Solution

Un **laser monomode longitudinal** ou une **raie isolée d’une lampe spectrale** fournit une lumière quasi monochromatique. On sélectionne la raie de la lampe avec un filtre interférentiel ou un monochromateur. Dans les deux cas, un **polariseur linéaire** placé en aval fixe la direction de polarisation.

### QI.2

#### Solution

On éclaire un polariseur fixe suivi d’une cellule, d’un analyseur orientable et d’un détecteur. On relève l’orientation de l’analyseur à l’extinction avec la cellule vide, ou remplie du solvant inactif pour une solution. On introduit le milieu actif, puis on tourne l’analyseur jusqu’à retrouver l’extinction. Celle-ci confirme que la polarisation émergente est rectiligne. **Le déplacement angulaire algébrique entre les deux positions d’extinction donne la rotation $\alpha$ modulo $\pi$**.

## Partie II — Théorie de FRESNEL : notion de biréfringence circulaire

### QII.1

#### Solution

- Si les amplitudes sont réelles, les deux composantes sont proportionnelles au même cosinus. La polarisation est **rectiligne**, dans la direction de $E_{0x}\vec e_x+E_{0y}\vec e_y$ pour un champ non nul.
- Si les amplitudes sont complexes, à $z$ fixé, on peut écrire $E_x=A_x\cos u$ et $E_y=A_y\cos(u+\delta)$. Ici $u$ est la phase de la première composante et $\delta$ le déphasage de la seconde. L’extrémité du champ décrit en général une **ellipse**. Le cas est rectiligne si une composante s’annule ou si le déphasage vaut zéro modulo $\pi$. Il est circulaire si les deux amplitudes non nulles sont égales et en quadrature.
- Pour l’amplitude $(E_0,iE_0,0)$, posons $\psi=kz-\omega t$. Le champ réel vaut $E_0(\cos\psi\,\vec e_x-\sin\psi\,\vec e_y)$. À position fixée, à partir de $\psi=0$, le champ tourne de $\vec e_x$ vers $\vec e_y$ lorsque le temps augmente. C’est la **circulaire gauche** dans la convention du sujet, vue dans le sens antihoraire par un observateur en aval qui regarde la source.
- Avec $(E_0,-iE_0,0)$, le signe de la composante suivant $\vec e_y$ s’inverse. Le champ tourne dans l’autre sens. C’est la **circulaire droite**.

### QII.2

#### Solution

Les deux amplitudes complexes, avec le même facteur de propagation dans le milieu incident, s’ajoutent selon

$$
\boxed{
E_0\vec e_x=\frac{E_0}{2}(\vec e_x+i\vec e_y)+\frac{E_0}{2}(\vec e_x-i\vec e_y)
}
$$

Les termes à droite sont respectivement les composantes gauche et droite.

### QII.3

#### Solution

$$
\boxed{n_g=n_0-\delta n}
$$

$$
\boxed{n_d=n_0+\delta n}
$$

On pose $k_0=\omega/c$. Dans le modèle de Fresnel du sujet, on conserve les mêmes amplitudes pour les deux composantes et on tient compte de leur déphasage dans le milieu. Leur somme s’écrit

$$
\underline{\vec E}(z,t)=\frac{E_0}{2}e^{i(k_0n_0z-\omega t)}
\left[e^{-ik_0\delta n z}(\vec e_x+i\vec e_y)+e^{ik_0\delta n z}(\vec e_x-i\vec e_y)\right]
$$

$$
\underline{\vec E}(z,t)=E_0e^{i(k_0n_0z-\omega t)}
\left[\cos(k_0\delta n z)\vec e_x+\sin(k_0\delta n z)\vec e_y\right]
$$

Le vecteur entre crochets est réel. La polarisation demeure rectiligne et, à la sortie, son axe fait avec $Ox$ l’angle

$$
\boxed{\alpha\equiv\frac{\omega}{2c}(n_d-n_g)\ell\pmod{\pi}}
$$

### QII.4

#### Solution

Le miroir à incidence normale multiplie les deux composantes tangentielles par le même facteur $-1$. Dans les axes fixes, chaque vecteur circulaire garde donc son sens de rotation temporelle. Le sens de propagation s’inverse, ce qui échange les appellations gauche et droite. En biréfringence naturelle, le mode gauche à l’aller accumule la phase $k_g\ell$ à l’aller et $k_d\ell$ au retour. L’autre mode accumule la même phase totale. Les deux composantes se recombinent suivant $Ox$. **La rotation est compensée, comme sur la figure 2.a.**

## Partie III — Biréfringence circulaire induite ou effet FARADAY

Le modèle de l’électron élastiquement lié (III.1) donne les indices. Leur écart fixe la constante de Verdet (III.2).

### QIII.1.1

#### Solution

On pose $\psi=\varphi-\omega t$ et $\omega_c=eB_0/m$, algébrique. Le produit vectoriel qui intervient dans la force magnétique vaut

$$
\vec v\wedge\vec B_0=B_0\dot y\,\vec e_x-B_0\dot x\,\vec e_y
$$

Le principe fondamental de la dynamique appliqué à l’électron de charge $-e$ donne

$$
\boxed{\ddot x+\omega_1^2 x=-\frac{eE_0}{m}\cos\psi-\omega_c\dot y}
$$

$$
\boxed{\ddot y+\omega_1^2 y=\frac{eE_0}{m}\sin\psi+\omega_c\dot x}
$$

$$
\boxed{\ddot z+\omega_1^2 z=0}
$$

### QIII.1.2

#### Solution

Pour le mouvement proposé, $\dot x=a\omega\sin\psi$ et $\dot y=a\omega\cos\psi$. Les accélérations vérifient $\ddot x=-\omega^2x$ et $\ddot y=-\omega^2y$. Les deux équations transversales se réduisent à

$$
(\omega_1^2+\omega_c\omega-\omega^2)a=-\frac{eE_0}{m}
$$

Le déplacement longitudinal forcé est nul. Hors résonance, l’amplitude algébrique vaut

$$
\boxed{a=-\frac{eE_0}{m(\omega_1^2-\omega^2)+eB_0\omega}}
$$

### QIII.1.3

#### Solution

Chaque électron de charge $-e$ porte la vitesse calculée à la question précédente. La densité volumique de courant est

$$
\boxed{\vec j(M,t)=-Nea\omega\left(\sin\psi\,\vec e_x+\cos\psi\,\vec e_y\right)}
$$

### QIII.1.4

#### Solution

À l’échelle de la propagation, le champ est transversal et ne dépend spatialement que de $z$. Sa divergence est donc nulle. On prend le rotationnel de Maxwell-Faraday et on substitue l’expression du rotationnel magnétique donnée par Maxwell-Ampère.

$$
\nabla\times(\nabla\times\vec E)=-\mu_0\frac{\partial\vec j}{\partial t}-\mu_0\varepsilon_0\frac{\partial^2\vec E}{\partial t^2}
$$

Le double rotationnel se réduit à $-\Delta\vec E$. Avec $\mu_0\varepsilon_0=1/c^2$, il vient

$$
\boxed{\Delta\vec E-\frac{1}{c^2}\frac{\partial^2\vec E}{\partial t^2}=\mu_0\frac{\partial\vec j}{\partial t}}
$$

### QIII.1.5

#### Solution

À la position considérée, la dérivée temporelle du courant de QIII.1.3 est

$$
\frac{\partial\vec j}{\partial t}=\frac{Nea\omega^2}{E_0}\vec E
$$

On rétablit pour la propagation la phase spatiale $\varphi=k_gz$, figée seulement à l’échelle du mouvement électronique. Comme $\Delta\vec E=-k_g^2\vec E$, l’équation d’onde donne

$$
\frac{\omega^2}{c^2}-k_g^2=\mu_0\frac{Nea\omega^2}{E_0}
$$

Avec $k_g=n_g\omega/c$ et l’amplitude de QIII.1.2, on obtient

$$
\boxed{n_g^2=1+\frac{\omega_p^2}{\omega_1^2+\omega_c\omega-\omega^2}}
$$

$$
\boxed{\omega_p^2=\frac{Ne^2}{m\varepsilon_0}}
$$

$$
\boxed{\omega_c=\frac{eB_0}{m}}
$$

### QIII.1.6

#### Solution

Pour la circulaire droite, le champ réel vaut $E_0(\cos\psi\,\vec e_x+\sin\psi\,\vec e_y)$, avec la phase du mode droit. On pose $x=a_d\cos\psi$ et $y=a_d\sin\psi$.

Cette fois $\dot y=-a_d\omega\cos\psi$. Les équations en $x$ et $y$ donnent toutes deux

$$
(\omega_1^2-\omega_c\omega-\omega^2)a_d=-\frac{eE_0}{m}
$$

Le courant reste $\vec j=-Ne\vec v$. L’accélération vaut $-\omega^2(a_d/E_0)\vec E$, donc $\partial_t\vec j=(Nea_d\omega^2/E_0)\vec E$. En reportant dans l’équation d’onde, on obtient, dans le domaine de propagation,

$$
\boxed{n_d=\sqrt{1+\frac{\omega_p^2}{\omega_1^2-\omega_c\omega-\omega^2}}}
$$

### QIII.2.1

#### Solution

Posons $D=\omega_1^2-\omega^2$. La différence des carrés obtenus en QIII.1.5 et QIII.1.6 vaut

$$
n_d^2-n_g^2=\frac{2\omega_p^2\omega_c\omega}{D^2-\omega_c^2\omega^2}
$$

On divise par $n_d+n_g$. Les corrections aux carrés des indices sont petites, donc $n_d+n_g\simeq2$. Dans les conditions $\omega\ll\omega_1$ et $|\omega_c|\ll\omega_1$, le dénominateur de la différence des carrés est équivalent à $\omega_1^4$. Il vient

$$
n_d-n_g\simeq\frac{\omega_p^2\omega_c\omega}{\omega_1^4}
$$

En utilisant QII.3 et $\omega_c=eB_0/m$, on identifie, pour l’angle en radians,

$$
V_e\simeq\frac{e\omega_p^2\omega^2}{2mc\omega_1^4}
$$

La conversion en longueurs d’onde donne

$$
\boxed{V_e\simeq\frac{e\omega_p^2\lambda_1^4}{8\pi^2mc^3\lambda^2}}
$$

L’unité usuelle est $\mathrm{rad\,T^{-1}\,m^{-1}}$.

### QIII.2.2

#### Solution

Le champ $\vec B_0$ garde sa direction après réflexion. Pour un même vecteur circulaire exprimé dans les axes fixes, la rotation temporelle du champ et le signe du terme magnétique dans l’équation électronique sont conservés. Le signe du vecteur d’onde n’intervient pas dans cette réponse locale. Chaque composante fixe accumule donc deux fois sa phase de propagation à l’aller, en plus de la phase de réflexion commune. **La rotation est doublée, comme sur la figure 2.b, conformément au modèle.**

### QIII.2.3

#### Solution

Le champ d’un solénoïde infini vaut $B_0=\mu_0 n I$ en choisissant le sens de $I$. En valeur absolue,

$$
|I|=\frac{|\alpha|}{|V_e|\ell\mu_0 n}
$$

Avec l’angle et la constante de Verdet tous deux exprimés en degrés,

$$
|I|\simeq\frac{10}{10^2\times 0{,}30\times 4\pi\,10^{-7}\times 10^5}\ \mathrm A
$$

$$
\boxed{|I|\simeq 3\ \mathrm A}
$$

Il s’agit d’un ordre de grandeur, la constante de Verdet du liquide étant seulement estimée.

## Partie IV — Biréfringence circulaire naturelle : du microscopique au macroscopique

On calcule les dipôles induits dans une molécule hélicoïdale (IV.1), puis leur contribution au champ transmis dans le modèle de Lord Rayleigh (IV.2).

### QIV.1.1

#### Solution

La composante du rappel selon $\vec e_Z$ est $-\mathrm d U/\mathrm d Z$. En fixant l’origine de l’énergie à $Z=0$,

$$
\boxed{U(Z)=\frac12 m\omega_1^2 Z^2}
$$

### QIV.1.2

#### Solution

On oriente le disque de rayon $r$ par $\vec e_Z$. Sa frontière est parcourue dans le sens de $\vec e_\theta$. Le théorème de Faraday donne

$$
2\pi r E(r,t)=-\pi r^2\dot B(t)
$$

$$
\boxed{E(r,t)=\frac{rB_0\omega}{2}\sin(\omega t)}
$$

### QIV.1.3

#### Solution

Sur l’hélice, $Z=P\theta$ et $\vec v=R\dot\theta\,\vec e_\theta+\dot Z\,\vec e_Z$. On pose $S=R^2+P^2$. La norme au carré de la vitesse donne

$$
\boxed{K=\frac{mS}{2P^2}\dot Z^2}
$$

On projette la dynamique sur le vecteur tangent $\vec\tau=\partial\overrightarrow{OM_1}/\partial Z$.

$$
\vec \tau=\frac{R}{P}\vec e_\theta+\vec e_Z
$$

La réaction de la liaison et la force magnétique sont orthogonales à $\vec\tau$, la seconde parce que la vitesse est portée par la tangente. La composante radiale de l’accélération disparaît dans la projection. Il reste

$$
\frac{mS}{P^2}\ddot Z+m\omega_1^2Z=-\frac{eR}{P}E(R,t)
$$

$$
\boxed{\omega_0^2=\frac{\omega_1^2P^2}{S}}
$$

$$
\boxed{\ddot Z+\omega_0^2Z=-\frac{eB_0PR^2}{2mS}\omega\sin(\omega t)}
$$

### QIV.1.4

#### Solution

Avec QIV.1.2, l’équation précédente a pour second membre $[ePR^2/(2mS)]\dot B(t)$. En régime forcé hors résonance, $\ddot Z=-\omega^2Z$. Comme $p_Z=-eZ$, il vient

$$
\boxed{p_Z(t)=\beta_1\dot B(t)}
$$

$$
\boxed{\beta_1=\frac{e^2PR^2}{2mS(\omega^2-\omega_0^2)}}
$$

Le dipôle a aussi une composante radiale. En effet,

$$
\vec p(t)=-eR\vec e_r(\theta)-eZ\vec e_Z
$$

**Pour une hélice de rayon non nul, le dipôle d’un seul brin n’est pas parallèle à $\vec e_Z$.**

### QIV.1.5

#### Solution

Les deux brins sont images l’un de l’autre par une rotation de $\pi$ autour de $\vec e_Z$. Ils ont la même réponse forcée $Z(t)$, car le champ induit exerce la même action suivant leur tangente respective. Pour cette même cote, leurs composantes radiales sont opposées. La somme des moments dipolaires de QIV.1.4 donne

$$
\vec p(t)=-e\bigl(\overrightarrow{OM_1}+\overrightarrow{OM_2}\bigr)
$$

$$
\vec p(t)=-2eZ(t)\vec e_Z
$$

$$
\boxed{\vec p(t)=2\beta_1\frac{\mathrm d\vec B}{\mathrm dt}}
$$

### QIV.1.6

#### Solution

Avec $\vec u$ unitaire suivant l’axe moléculaire, le modèle axial donne

$$
\vec p(t)=2\beta_1\left(\vec u\cdot\frac{\mathrm d\vec B}{\mathrm dt}\right)\vec u
$$

Projeter cette réponse sur l’axe du champ fournit un second facteur $\cos\eta$. Les composantes transverses ont une moyenne nulle par symétrie azimutale. L’isotropie rend équiprobables les éléments d’angle solide. L’intégration sur l’azimut donne la densité $\tfrac12\sin\eta$ pour l’angle polaire $\eta$. On obtient

$$
\left\langle\cos^2\eta\right\rangle=\frac12\int_0^\pi\cos^2\eta\,\sin\eta\,\mathrm d\eta
$$

$$
\left\langle\cos^2\eta\right\rangle=\frac13
$$

On en déduit

$$
\boxed{\left\langle\vec p(t)\right\rangle=\beta_e\frac{\mathrm d\vec B}{\mathrm dt}}
$$

$$
\boxed{\beta_e=\frac{e^2PR^2}{3mS(\omega^2-\omega_0^2)}}
$$

### QIV.1.7

#### Solution

La force électrique $-eE(t)\vec e_Z$ donne $-eE(t)$ en projection sur la tangente $\vec\tau$ définie en QIV.1.3. Le facteur devant $\ddot Z$ est le même qu’en QIV.1.3 et vaut $mS/P^2$. Pour chacun des deux brins, on obtient

$$
\boxed{\ddot Z+\omega_0^2Z=-\frac{eP^2}{mS}E_0\cos(\omega t)}
$$

### QIV.1.8

#### Solution

On prend $\vec e_r$ et $\vec e_\theta$ sur le premier brin. Pour les deux brins, de même $Z(t)$ et de même $\theta(t)$ dans leurs paramétrisations, on peut écrire

$$
\overrightarrow{OM_{1,2}}=\pm R\vec e_r+Z\vec e_Z
$$

$$
\vec v_{1,2}=\pm R\dot\theta\,\vec e_\theta+\dot Z\vec e_Z
$$

Dans la somme des deux produits vectoriels, les termes transverses sont opposés et les deux termes axiaux s’ajoutent. Avec $\dot\theta=\dot Z/P$, le moment vaut

$$
\vec M=-eR^2\frac{\dot Z}{P}\vec e_Z
$$

La solution harmonique forcée de QIV.1.7 est

$$
Z(t)=\frac{eP^2}{mS(\omega^2-\omega_0^2)}E(t)
$$

Il en résulte

$$
\boxed{\vec M(t)=-\beta_2\frac{\mathrm d\vec E}{\mathrm dt}}
$$

$$
\boxed{\beta_2=\frac{e^2PR^2}{mS(\omega^2-\omega_0^2)}}
$$

Le coefficient moyen $\beta_m$ donné dans le sujet vérifie $\beta_m=\beta_2/3$.

### QIV.2.1

#### Solution

On additionne le champ incident et les deux champs rayonnés. Tous ont le même facteur temporel et spatial. On trouve

$$
\boxed{
\vec E(z,t)=E_0\cos(k_0z-\omega t)
\left[\vec e_x+\frac{\beta_e+\beta_m}{2\varepsilon_0}k_0^2Nh\,\vec e_y\right]
}
$$

L’axe de polarisation est fixe. Sa pente dans le plan transverse vaut

$$
\tan\alpha=\frac{\beta_e+\beta_m}{2\varepsilon_0}k_0^2Nh
$$

Dans les hypothèses de couche mince et d’observation lointaine du modèle, pour une rotation très faible,

$$
\boxed{\alpha\simeq\frac{\beta_e+\beta_m}{2\varepsilon_0}k_0^2Nh}
$$

### QIV.2.2

#### Solution

Choisissons le plan miroir $XZ$, l’azimut du plan pouvant être fixé en tournant les axes. La réflexion conserve $X$ et $Z$ et change $Y$ en $-Y$. Avec le paramètre $\theta$ d’origine, les deux hélices images ont donc pour équations

$$
X_{1,2}=\pm R\cos\theta
$$

$$
Y_{1,2}=\mp R\sin\theta
$$

$$
Z_{1,2}=P\theta
$$

On reprend la forme initiale en posant $\theta'=-\theta$. Les équations transversales retrouvent leur forme et l’équation axiale devient $Z_{1,2}=-P\theta'$.

La réflexion change le signe de $P$, tandis que $S$ et $\omega_0^2$ sont inchangés. Les coefficients $\beta_e$ et $\beta_m$ changent donc de signe. **La rotation de l’énantiomère est $-\alpha$.**

## Partie V — Mise en évidence et mesure de rotations faibles

La réfraction met en évidence le faible écart d’indices (V.1). Les passages multiples dans une cavité renforcent l’effet Faraday (V.2).

### QV.1.1

#### Solution

Les angles de réfraction sont mesurés depuis la normale. Pour chaque composante, la loi de Snell-Descartes donne

$$
n_g\sin\theta_g=n_{\rm air}\sin\phi
$$

$$
n_d\sin\theta_d=n_{\rm air}\sin\phi
$$

D’après QII.3, avec $\alpha/\ell$ en radians par mètre,

$$
\delta n=\frac{\lambda_0}{2\pi}\frac{\alpha}{\ell}
$$

La conversion de $7{,}5\ \mathrm{deg\,cm^{-1}}$ donne $25\pi/6\ \mathrm{rad\,m^{-1}}$.

$$
\delta n\simeq 1{,}3\times10^{-6}
$$

Pour l’indice moyen, l’angle est défini par $n_0\sin\theta_0=n_{\rm air}\sin\phi$. Il vaut environ $20^\circ$. À incidence fixée, la différentiation de la loi de réfraction donne $\mathrm d\theta/\mathrm dn=-\tan\theta/n$. Comme l’écart d’indices est très faible,

$$
\theta_g-\theta_d\simeq\frac{2\delta n}{n_0}\tan\theta_0
$$

$$
\boxed{\theta_g-\theta_d\simeq 6{,}4\times10^{-7}\ \mathrm{rad}}
$$

La composante gauche, d’indice inférieur, est la plus éloignée de la normale. **La séparation est inférieure au microradian**, ce qui rend difficile sa mise en évidence directe.

### QV.1.2

#### Solution

Sur les deux dessins de la figure 5.b, le rayon entre horizontalement dans le milieu 1. Le milieu 2 forme le triangle central, pointe en bas. Les deux tracés sont superposés ci-dessous, avec des angles agrandis. $A$ est l’entrée dans le triangle. Les composantes gauche et droite en sortent respectivement en $G$ et $D$.

~~~text
                      milieu 2
          ╲                         ╱         ↗ gauche
           ╲                       ╱      ↗
            ╲                 ↗   G   ↗
             ╲       ↗           ╱
   ───────────A                 ╱
               ╲     ↘         ╱
                ╲          ↘  D
                 ╲           ╱   ↘
                  ╲         ╱        ↘ droite
                   ╲       ╱
                    ╲     ╱
                     ╲   ╱
                      ╲ ╱
                       V
        milieu 1                  milieu 1
~~~

Au premier flanc, la normale dirigée vers le triangle pointe vers le haut et la droite. Le rayon gauche passe de $n_0-\delta n$ à $n_0+\delta n$ et se rapproche de la normale. Au second flanc, la normale de sortie pointe vers le bas et la droite. Le rayon gauche revient à $n_0-\delta n$ et s’écarte de cette normale, ce qui accentue sa déviation vers le haut. Le rayon droit subit les variations d’indice inverses et les deux déviations se font vers le bas. La face extérieure de sortie, verticale, conserve le sens de chaque inclinaison.

**Une série de prismes d’activités alternées, orientés pour que ces déviations s’ajoutent, augmente la séparation angulaire des deux composantes**, qui se traduit aussi par une séparation spatiale en aval.

### QV.2.1

#### Solution

Pour émerger après $p$ allers-retours, le champ est transmis deux fois, réfléchi $2p$ fois et traverse $2p+1$ fois la cavité. Ainsi,

$$
\boxed{\underline E_p(d^+)=T R^p e^{i(2p+1)\delta\phi}\underline E_i}
$$

L’amplitude totale est la somme cohérente de cette série géométrique de raison $q=Re^{2i\delta\phi}$, de module $R<1$.

$$
\boxed{\underline E_s=\frac{T e^{i\delta\phi}}{1-Re^{2i\delta\phi}}\underline E_i}
$$

### QV.2.2

#### Solution

Pour un champ incident non nul, la somme au-delà du rang $f$ vaut $q^{f+1}\underline E_s$. L’écart relatif au champ total est donc

$$
\frac{\left|\underline E_s-\sum_{p=0}^f\underline E_p\right|}{|\underline E_s|}=R^{f+1}
$$

Le plus petit entier compatible avec $R^{f+1}\le 0{,}01$ est

$$
\boxed{f_{\min}=\left\lceil\frac{\ln(0{,}01)}{\ln R}\right\rceil-1}
$$

Comme $-\ln R\simeq 1-R$ au voisinage de $1$,

$$
f\simeq\frac{\ln 100}{1-R}
$$

Pour $R=0{,}999$,

$$
\boxed{f\simeq 4{,}6\times10^3}
$$

Le dernier rang retenu est de l’ordre de quelques milliers, et la somme partielle comporte $f+1$ termes.

### QV.2.3

#### Solution

Sur la résonance choisie, les champs transmis sont en phase optique. Dans le plan transverse, on peut les placer à la même origine. Pour $\alpha>0$ et les premiers ordres à faible rotation, les directions s’ordonnent comme dans le croquis, dont les angles sont agrandis.

~~~text
Oy
↑
│  ↗ p = 2
│  ╱  ↗ p = 1
│ ╱ ╱    ↗ p = 0
│╱╱  ╱───
O────────────────────→ Ox
~~~

Leurs coordonnées polaires précisent la construction. La direction s’éloigne de $Ox$ à chaque aller-retour tandis que la longueur de la flèche décroît lentement pour $R$ proche de $1$.

| Flèche | Angle depuis $Ox$, compté vers $Oy$ | Longueur |
|---|---|---|
| $\vec E_0$ | $\alpha$ | $E_0(1-R)$ |
| $\vec E_1$ | $3\alpha$ | $E_0(1-R)R$ |
| $\vec E_2$ | $5\alpha$ | $E_0(1-R)R^2$ |
| $\vec E_p$ | $(2p+1)\alpha$ | $E_0(1-R)R^p$ |

La diagonale de la construction par parallélogrammes donne le champ total. Tant que les angles des termes de poids appréciable restent faibles, ces flèches renforcent la composante selon $Oy$. Pour quantifier l’effet, on représente géométriquement le vecteur réel dans le plan par son affixe $F=E_{s,x}+iE_{s,y}$. Alors

$$
F=E_0(1-R)\sum_{p=0}^{\infty}R^pe^{i(2p+1)\alpha}
$$

$$
F=\frac{E_0(1-R)}{(1-R)\cos\alpha-i(1+R)\sin\alpha}
$$

$$
\tan\alpha_{\rm sortie}=\frac{1+R}{1-R}\tan\alpha
$$

Si $(1+R)|\alpha|/(1-R)\ll1$, on obtient

$$
\boxed{\alpha_{\rm sortie}\simeq\frac{1+R}{1-R}\alpha}
$$

Le gain angulaire est de l’ordre de $2\times10^3$ pour la réflectivité de QV.2.2.

En **activité naturelle**, chaque aller-retour compense la rotation (QII.4). Toutes les flèches font donc l’angle $\alpha$ de la traversée supplémentaire avec $Ox$. Leurs poids $(1-R)R^p$ ont pour somme $1$, de sorte que

$$
\vec E_s=E_0(\cos\alpha\,\vec e_x+\sin\alpha\,\vec e_y)
$$

$$
\boxed{\alpha_{\rm sortie}\equiv\alpha\pmod{\pi}}
$$

La rotation naturelle reste de l’ordre de $k_0|\delta n|\ell$, celui d’un passage. **La cavité ne l’amplifie pas.**

## Bilan

La différence des indices circulaires produit une rotation proportionnelle à l’épaisseur traversée. Les indices liés aux polarisations circulaires s’échangent au retour pour l’activité naturelle, tandis que le champ magnétique extérieur maintient la réponse de chaque mode dans les axes fixes pour l’effet Faraday. Cette distinction explique le gain de la cavité pour la rotation Faraday. Dans le modèle naturel, l’inversion du pas de l’hélice inverse le pouvoir rotatoire.
