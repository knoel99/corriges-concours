# X-ENS PC — Physique B 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures, sans calculatrice, étudie la dynamique de lignes de tourbillon dans un fluide parfait incompressible. Les Q1 à Q5 établissent l'analogie avec la magnétostatique. Les quatre parties portent ensuite sur les tourbillons rectilignes et l'effet d'une paroi, les anneaux, les ondes de Kelvin et l'instabilité des tourbillons de sillage. L'épreuve comporte 35 questions.

## Dynamique de lignes de tourbillon dans les fluides parfaits

### Q1

#### Solution

Dans la limite magnétostatique, l'équation de Maxwell-Ampère est

$$
\boxed{\operatorname{rot}\mathbf B=\mu_0\mathbf j}
$$

L'équation (1) donne la correspondance $\mathbf u\leftrightarrow\mathbf B$ et $\boldsymbol\omega\leftrightarrow\mu_0\mathbf j$.

### Q2

#### Solution

L'autre équation locale pour le champ magnétique est $\operatorname{div}\mathbf B=0$. Dans le fluide, elle devient

$$
\boxed{\operatorname{div}\mathbf u=0}
$$

La conservation de la masse s'écrit $\mathrm D\rho/\mathrm Dt+\rho\operatorname{div}\mathbf u=0$. L'incompressibilité impose $\mathrm D\rho/\mathrm Dt=0$, ce qui donne l'équation annoncée.

### Q3

#### Solution

Soit $\mathcal C$ un contour fermé orienté et $S$ une surface qui s'appuie sur lui. La normale à $S$ est orientée par la règle de la main droite. En magnétostatique,

$$
\oint_{\mathcal C}\mathbf B\cdot\mathrm d\boldsymbol\ell=\mu_0 I_{\text{enlacé}}
$$

où $I_{\text{enlacé}}$ est la somme algébrique des intensités traversant $S$. Par analogie, ou par application du théorème de Stokes à l'équation (1),

$$
\boxed{\oint_{\mathcal C}\mathbf u\cdot\mathrm d\boldsymbol\ell=\iint_S\boldsymbol\omega\cdot\mathrm d\mathbf S}
$$

Dans le modèle des filaments, ce flux est la somme algébrique des circulations des lignes qui traversent $S$, chaque traversée étant comptée avec son signe.

### Q4

#### Solution

On définit les symétries à partir des flèches de la distribution de vorticité, traitées comme celles des courants équivalents. Pour une réflexion $S$, une distribution symétrique vérifie $\boldsymbol\omega(S\mathbf x)=S\boldsymbol\omega(\mathbf x)$. Une distribution antisymétrique vérifie $\boldsymbol\omega(S\mathbf x)=-S\boldsymbol\omega(\mathbf x)$.

Comme le champ magnétique de cette distribution de courants, le champ induit change de loi de transformation sous la réflexion. Pour une distribution symétrique, $\mathbf u(S\mathbf x)=-S\mathbf u(\mathbf x)$, et pour une distribution antisymétrique, $\mathbf u(S\mathbf x)=S\mathbf u(\mathbf x)$. En un point du plan, $S\mathbf x=\mathbf x$. La vitesse est donc **normale à un plan de symétrie et tangente à un plan d'antisymétrie**, dans la convention précisée.

### Q5

#### Solution

La ligne infinie est invariante par translation selon $z$ et par rotation autour de $(Oz)$. En tout point hors de l'axe, le plan méridien passant par ce point est un plan de symétrie de la distribution. La vitesse est selon $\mathbf e_\theta$ et sa composante azimutale ne dépend que de $r$.

Sur un cercle de rayon $r$ orienté positivement, le théorème de circulation donne $2\pi r u_\theta(r)=\Gamma$. Il vient, pour $r>0$,

$$
\boxed{\mathbf u(r)=\frac{\Gamma}{2\pi r}\,\mathbf e_\theta}
$$

Le modèle de ligne idéale est singulier sur l'axe.

## 1. Mouvement de lignes de vorticité

### Q6

#### Solution

Les symétries sont celles de Q5. Pour un disque de rayon $r$ normal à $\mathbf e_z$, le flux de vorticité est $\Omega\pi\min(r,a)^2$. En divisant par la longueur du contour, on obtient, pour $0<r\leq a$,

$$
\boxed{\mathbf u=\frac{\Omega r}{2}\,\mathbf e_\theta}
$$

Pour $r>a$, on obtient

$$
\boxed{\mathbf u=\frac{\Omega a^2}{2r}\,\mathbf e_\theta}
$$

Sur l'axe, $\mathbf u=\mathbf 0$ par continuité. Les deux expressions se raccordent en $r=a$.

### Q7

#### Solution

Les particules suivent des cercles de rayon $r$ et de cote $z$ constants, ou restent sur l'axe. La valeur de $\boldsymbol\omega$ et sa direction $\mathbf e_z$ sont indépendantes de l'angle azimutal, et aucune particule ne traverse la frontière $r=a$. L'advection laisse donc le champ de vorticité invariant. **Le tube reste fixe et stationnaire**, avec une rotation des particules fluides autour de son axe.

### Q8

#### Solution

Pour une ligne orientée selon $+\mathbf e_x$ de circulation algébrique $\Gamma_i$, si $\boldsymbol\rho_{i\to j}$ est le vecteur transverse allant de la ligne $i$ à la ligne $j$, Q5 donne

$$
\mathbf u_{i\to j}=\frac{\Gamma_i\,\mathbf e_x\times\boldsymbol\rho_{i\to j}}{2\pi\lVert\boldsymbol\rho_{i\to j}\rVert^2}
$$

De 1 vers 2, $\boldsymbol\rho_{1\to2}=-\ell\mathbf e_y$ et $\Gamma_1=\Gamma_0$. De 2 vers 1, $\boldsymbol\rho_{2\to1}=+\ell\mathbf e_y$ et $\Gamma_2=-\Gamma_0$. Comme $\mathbf e_x\times\mathbf e_y=\mathbf e_z$, on obtient

$$
\boxed{\mathbf u_{1\to2}=-\frac{\Gamma_0}{2\pi\ell}\,\mathbf e_z}
$$

$$
\boxed{\mathbf u_{2\to1}=\mathbf u_{1\to2}}
$$

Les vitesses propres des deux lignes droites sont nulles. Les vitesses induites sont uniformes le long des lignes et identiques, ce qui préserve leur parallélisme et leur écartement. Chaque ligne se translate donc à vitesse constante dans la direction $-\mathbf e_z$.

### Q9

#### Solution

La paroi fixe est imperméable. La composante normale de la vitesse y est nulle, ce qui donne

$$
\boxed{u_y(x,0,z,t)=0}
$$

Le modèle de fluide parfait autorise le glissement tangentiel sur la paroi.

### Q10

#### Solution

La ligne réelle est en $y=d$ sur la figure 3. La réflexion dans le plan $y=0$ conserve la direction $\mathbf e_x$. En plaçant l'image en $y=-d$ et en lui donnant la circulation algébrique

$$
\boxed{\Gamma_f=-\Gamma_0}
$$

selon $+\mathbf e_x$, on obtient une distribution antisymétrique au sens de Q4. La vitesse est tangente au plan de la paroi et vérifie Q9. La ligne réelle est entraînée par l'image distante de $2d$. D'après Q8,

$$
\boxed{\mathbf u_{\mathrm{ligne}}=-\frac{\Gamma_0}{4\pi d}\,\mathbf e_z}
$$

La distance à la paroi reste égale à $d$. Le mouvement est une translation rectiligne uniforme parallèle à la paroi, vers les $z$ décroissants.

## 2. Anneau de vorticité

### Q11

#### Solution

Le plan de l'anneau est un plan de symétrie de la distribution de flèches tangentes à l'anneau. D'après Q4, la vitesse qu'il induit dans ce plan est axiale. Par invariance sous les rotations autour de $(Ox)$, sa composante selon $\mathbf e_x$ a la même valeur en tout point de l'anneau. Dans le modèle de vitesse propre de l'énoncé, on a donc

$$
\boxed{\mathbf u=V\mathbf e_x}
$$

La ligne se translate sans se déformer. Sa géométrie et sa circulation étant conservées dans le fluide infini, la translation est uniforme.

### Q12

#### Solution

Le membre de droite de (3) a pour dimension $L^{\alpha+2\beta}T^{-\beta}$. On identifie avec $LT^{-1}$, d'où $\beta=1$ et $\alpha=-1$. La vitesse algébrique selon l'axe est

$$
\boxed{V=\frac{C\Gamma}{R}}
$$

### Q13

#### Solution

Près du fond, une portion de l'anneau et son image sont localement deux lignes rectilignes opposées à distance $2Z$. L'anneau descendant est orienté selon $-\mathbf e_\theta$ et son image selon $+\mathbf e_\theta$. Le déplacement de l'image vers l'anneau est selon $+\mathbf e_z$, ce qui donne une vitesse selon $+\mathbf e_r$. On estime ainsi la circulation absolue par

$$
|\Gamma|\simeq4\pi\overline Z\,\frac{R_{\mathrm{dernier}}-R_{\mathrm{antépénultième}}}{2\Delta t}
$$

Les trois derniers points de la figure 5 du PDF donnent $\overline Z\simeq0{,}30\,\mathrm{cm}$ et des rayons d'environ $0{,}75$, $0{,}92$ et $1{,}07\,\mathrm{cm}$. En utilisant $\Delta t=0{,}21\,\mathrm s$, on trouve une vitesse radiale d'environ $0{,}75\,\mathrm{cm\,s^{-1}}$, d'où

$$
\boxed{|\Gamma|\simeq2{,}8\times10^{-4}\,\mathrm{m^2\,s^{-1}}}
$$

### Q14

#### Solution

Au début de la trajectoire, le rayon est presque constant et l'anneau descend à la vitesse propre donnée par Q12. L'estimation du coefficient est

$$
C\simeq\frac{\overline R\,|\Delta Z|}{|\Gamma|\,\Delta t_{\mathrm{mesure}}}
$$

Sur les quatre premiers points de la figure 5, on lit $\overline R\simeq0{,}58\,\mathrm{cm}$ et une baisse de hauteur d'environ $0{,}8\,\mathrm{cm}$ en $0{,}63\,\mathrm s$. Cela donne une vitesse axiale de norme voisine de $1{,}3\,\mathrm{cm\,s^{-1}}$. Avec la circulation de Q13,

$$
\boxed{C\simeq0{,}26}
$$

### Q15

#### Solution

Le moment magnétique d'une spire de courant est le produit de $I$ par sa surface orientée. Dans (4), le facteur qui serait $\mu_0$ en magnétostatique est incorporé au moment. En remplaçant $\mu_0 I$ par $\Gamma$, il vient

$$
\boxed{\mathbf m=\Gamma\pi R^2\,\mathbf e_x}
$$

Pour $\Gamma>0$, le champ axial est orienté vers $+\mathbf e_x$ de part et d'autre du centre $O$. En coupe méridienne, les branches extérieures reviennent du côté $x>0$ vers le côté $x<0$. Le croquis représente le champ dipolaire à grande distance.

```text
                ╭────────←────────╮
                 ╲                ╱
                  ↘              ↗
   ────────────→──────── O ────────────→──── x
                  ↗              ↘
                 ╱                ╲
                ╰────────←────────╯
```

### Q16

#### Solution

Sur le demi-axe positif, $\cos\theta=1$ et $\mathbf e_r=\mathbf e_x$. Sur le demi-axe négatif, $\cos\theta=-1$ et $\mathbf e_r=-\mathbf e_x$. Le terme polaire en $\mathbf e_\theta$ est nul sur les deux demi-axes. En reportant le moment de Q15 dans (4), la vitesse dipolaire à distance $L\gg R$ est

$$
\boxed{\mathbf u\simeq\frac{\Gamma R^2}{2L^3}\,\mathbf e_x}
$$

### Q17

#### Solution

L'anneau 2 se trouve du côté positif de l'axe de l'anneau 1. L'anneau 1 se trouve du côté négatif de celui de l'anneau 2. Q16 donne, dans l'approximation où les champs induits sont uniformes sur les anneaux receveurs,

$$
\boxed{\mathbf u_{1\to2}\simeq\frac{\Gamma_1R_1^2}{2\xi^3}\,\mathbf e_x}
$$

$$
\boxed{\mathbf u_{2\to1}\simeq\frac{\Gamma_2R_2^2}{2\xi^3}\,\mathbf e_x}
$$

### Q18

#### Solution

Les contributions axiales uniformes conservent les rayons dans ce modèle. En ajoutant la vitesse propre de chaque anneau à la vitesse due à l'autre, on obtient

$$
\dot x_1=\frac{C\Gamma_1}{R_1}+\frac{\Gamma_2R_2^2}{2\xi^3}
$$

$$
\dot x_2=\frac{C\Gamma_2}{R_2}+\frac{\Gamma_1R_1^2}{2\xi^3}
$$

En soustrayant la première équation de la seconde,

$$
\boxed{\dot\xi=C\left(\frac{\Gamma_2}{R_2}-\frac{\Gamma_1}{R_1}\right)+\frac{\Gamma_1R_1^2-\Gamma_2R_2^2}{2\xi^3}}
$$

### Q19

#### Solution

Avec les relations (5), l'équation se réduit à

$$
\dot\xi=\frac{C\Gamma_1\varepsilon}{R_1}-\frac{\delta\Gamma_1R_1^2}{2\xi^3}
$$

Le second membre est strictement croissant sur $\xi>0$. Son unique zéro est

$$
\boxed{\xi_c=R_1\left(\frac{\delta}{2C\varepsilon}\right)^{1/3}}
$$

Pour $\xi_0>\xi_c$, la vitesse relative est positive et le reste, donc les anneaux s'éloignent. Pour $0<\xi_0<\xi_c$, elle est négative et le rapprochement s'accentue. À $\xi_0=\xi_c$, les deux anneaux avancent à la même vitesse et l'écart reste constant. Ce seuil est instable, dans le domaine où l'approximation dipolaire s'applique.

### Q20

#### Solution

**Le modèle cesse d'être valable avant la rencontre.** L'approximation exige $R_1,R_2\ll\xi$. Dès que $\xi$ est de l'ordre des rayons, il faut tenir compte de la variation du champ induit sur chaque anneau et des déformations qui peuvent en résulter. Une éventuelle annulation de $\xi$ dans l'équation de Q18 serait une extrapolation hors de son domaine de validité.

## 3. Auto-induction d'une ligne de vorticité

### Q21

#### Solution

On regarde l'anneau depuis le côté $x>0$, avec $\mathbf e_y$ vers la droite et $\mathbf e_z$ vers le haut. On choisit $\mathbf x_0=R\mathbf e_y$.

La circulation directe autour de $\mathbf e_x$ donne la tangente $\mathbf t=\mathbf e_z$. La normale intérieure est $\mathbf n=-\mathbf e_y$.

```text
                    z
                    ↑
               .----│----.
             .'     │     '.   ↑ t
            /       │       \  │
           │        O    n ←───● x₀   ⊙ u
            \               /
             '.           .'
               '---------'              → y

         ⊙ désigne la direction +x, vers l'observateur.
```

Le produit $\mathbf e_z\times(-\mathbf e_y)$ vaut $\mathbf e_x$. La relation (6) rend donc

$$
\boxed{\mathbf u=\frac{C\Gamma}{R}\,\mathbf e_x}
$$

On retrouve le sens et la norme de la vitesse propre de l'anneau de Q11 et Q12.

### Q22

#### Solution

En posant $a=C\Gamma_0$, la loi d'auto-induction et les expressions (7) et (8) donnent

$$
\mathbf u=a\,\mathbf e_x\times\left(\frac{\partial^2Y}{\partial x^2}\mathbf e_y+\frac{\partial^2Z}{\partial x^2}\mathbf e_z\right)
$$

À cet ordre, la vitesse longitudinale est nulle. À abscisse fixée, les vitesses transverses sont donc $\partial_tY$ et $\partial_tZ$.

Les produits $\mathbf e_x\times\mathbf e_y=\mathbf e_z$ et $\mathbf e_x\times\mathbf e_z=-\mathbf e_y$ donnent

$$
\boxed{\frac{\partial Y}{\partial t}=-a\frac{\partial^2Z}{\partial x^2}}
$$

$$
\boxed{\frac{\partial Z}{\partial t}=a\frac{\partial^2Y}{\partial x^2}}
$$

### Q23

#### Solution

La substitution de (11) remplace $\partial_t$ par $i\omega$ et $\partial_x^2$ par $-k^2$. Ainsi,

$$
i\omega Y_0=ak^2 Z_0
$$

$$
i\omega Z_0=-ak^2 Y_0
$$

La condition d'existence d'un mode non nul donne $\omega^2=a^2k^4$. La dispersion est décrite par deux paraboles tangentes en l'origine.

$$
\boxed{\omega_\pm(k)=\pm ak^2}
$$

```text
                ω
                ↑
    ╲           │           ╱   +ak²
      ╲         │         ╱
        ╰────╮  │  ╭────╯
    ─────────╰──O──╯──────────→ k
        ╭────╯  │  ╰────╮
      ╱         │         ╲
    ╱           │           ╲   −ak²
```

Pour $k\ne0$, la vitesse de phase vaut $\omega_\pm/k=\pm ak$ et la vitesse de groupe vaut $\mathrm d\omega_\pm/\mathrm dk=\pm 2ak$. Elles dépendent de $k$, donc **les ondes sont dispersives**. À $k=0$, les équations décrivent un décalage uniforme et statique.

### Q24

#### Solution

Pour $k\ne0$, la première équation de Q23 donne

$$
\boxed{Z_0=\pm iY_0}
$$

avec le signe de la branche $\omega_\pm$. Les amplitudes sont égales et les composantes sont en quadrature. Après avoir absorbé la phase de $Y_0$ dans $\phi=\omega_\pm t-kx+\phi_0$, on écrit, avec $A=|Y_0|$,

$$
Y=A\cos\phi
$$

$$
Z=\mp A\sin\phi
$$

À abscisse fixée, le déplacement décrit un cercle dans le plan transverse. À instant fixé, la ligne est **une hélice d'axe $(Ox)$, de rayon $A$ et de pas $2\pi/|k|$**. Pour un même signe de $k$, les deux branches donnent les deux sens d'enroulement.

### Q25

#### Solution

La linéarisation de la tangente exige que la pente transverse soit petite devant l'unité. Pour le mode de Q24, la norme de cette pente est $|k|A$. La condition est donc

$$
\boxed{A\ll\frac{\lambda}{2\pi}}
$$

## 4. Sillage d'un avion

### Q26

#### Solution

Dans la coupe transverse, le point $P_i$ appartient à la ligne $i$. Les deux points sont à la cote commune $Z$. Ils sont symétriques par rapport à l'axe vertical $y=0$.

Le croquis correspond à $Y>0$ et $Z>0$.

```text
                         ↑ z
         P₂ ●            │            ● P₁   cote Z
            │            │            │
    ────────┼─────┼──────O──────┼─────┼────→ y
          −ℓ/2−Y −ℓ/2          ℓ/2  ℓ/2+Y
                  |←──── ℓ ────→|
            |← Y →|              |← Y →|
```

La distance est la valeur absolue de la différence des abscisses transverses.

$$
d(x,t)=|\ell+2Y(x,t)|
$$

Dans le régime de faibles déformations, le point $P_1$ reste du côté $y>0$ et

$$
\boxed{d(x,t)=\ell+2Y(x,t)}
$$

### Q27

#### Solution

Dans l'approximation des lignes rectilignes locales, la ligne 2 a une circulation $-\Gamma_0$ selon $+\mathbf e_x$, et le déplacement de la ligne 2 vers la ligne 1 est selon $+\mathbf e_y$. En appliquant Q8 à l'écart local,

$$
\boxed{\mathbf u_{2\to1}(x,t)=-\frac{\Gamma_0}{2\pi(\ell+2Y(x,t))}\,\mathbf e_z}
$$

### Q28

#### Solution

Pour $|Y|\ll\ell$, le développement de $(1+2Y/\ell)^{-1}$ au premier ordre donne

$$
\mathbf u_{2\to1}\simeq\left(-\frac{\Gamma_0}{2\pi\ell}+\frac{\Gamma_0}{\pi\ell^2}Y\right)\mathbf e_z
$$

L'induction mutuelle ne contribue qu'à la vitesse selon $\mathbf e_z$. En ajoutant l'auto-induction de Q22, on obtient

$$
\boxed{\frac{\partial Y}{\partial t}=-C\Gamma_0\frac{\partial^2 Z}{\partial x^2}}
$$

$$
\boxed{\frac{\partial Z}{\partial t}=C\Gamma_0\frac{\partial^2 Y}{\partial x^2}-\frac{\Gamma_0}{2\pi\ell}+\frac{\Gamma_0}{\pi\ell^2}Y}
$$

### Q29

#### Solution

Avec $\zeta=Z+\Gamma_0 t/(2\pi\ell)$, la dérivée seconde spatiale reste inchangée et le terme constant dans $\partial_t Z$ disparaît. Il vient

$$
\boxed{\frac{\partial Y}{\partial t}=-C\Gamma_0\frac{\partial^2\zeta}{\partial x^2}}
$$

$$
\boxed{\frac{\partial\zeta}{\partial t}=C\Gamma_0\frac{\partial^2Y}{\partial x^2}+\frac{\Gamma_0}{\pi\ell^2}Y}
$$

On se place dans un référentiel en translation descendante à la vitesse $\Gamma_0/(2\pi\ell)$, celle de la paire rectiligne de Q8.

### Q30

#### Solution

On pose $q=C\Gamma_0 k^2$ et $b=\Gamma_0/(\pi\ell^2)$. Avec la convention de phase de (15), les amplitudes obéissent à

$$
i\omega Y_0=q\zeta_0
$$

$$
i\omega\zeta_0=(b-q)Y_0
$$

Le déterminant doit être nul pour obtenir un mode propre non trivial. On trouve

$$
\boxed{\omega^2=q(q-b)}
$$

Pour $0<q<b$, $\omega$ est imaginaire pure. En posant $\sigma=\sqrt{q(b-q)}>0$, la branche $\omega=-i\sigma$ contient le facteur $\exp(\sigma t)$ et croît. L'autre branche décroît.

Pour $q>b$, les pulsations sont réelles et les solutions modales sont oscillantes. Pour $q=0$ ou $q=b$, la pulsation est nulle.

### Q31

#### Solution

Pour $k\ne0$, on définit $\lambda=2\pi/|k|$. L'égalité $q=b$ donne le seuil

$$
\boxed{\lambda_c=2\pi\ell\sqrt{\pi C}}
$$

Les modes de longueur d'onde finie $\lambda>\lambda_c$ admettent une branche croissante. Pour $0<\lambda<\lambda_c$, ils sont oscillants. Au seuil, la croissance exponentielle s'annule. Le mode uniforme $k=0$ a aussi un taux exponentiel nul.

### Q32

#### Solution

Dans l'intervalle instable, maximiser $\sigma$ revient à maximiser son carré, $q(b-q)$. Cette parabole concave atteint son maximum en $q=b/2$. Puisque $q/b=(\lambda_c/\lambda)^2$,

$$
\boxed{\lambda_m=\sqrt{2}\,\lambda_c}
$$

$$
\boxed{\lambda_m=2\pi\ell\sqrt{2\pi C}}
$$

### Q33

#### Solution

Le taux est nul pour $0<\lambda\leq\lambda_c$. Pour $\lambda>\lambda_c$,

$$
\boxed{\sigma(\lambda)=b\,\frac{\lambda_c}{\lambda}\sqrt{1-\left(\frac{\lambda_c}{\lambda}\right)^2}}
$$

Il augmente depuis le seuil, atteint $b/2$ en $\lambda_m$, puis décroît vers zéro comme $b\lambda_c/\lambda$.

```text
    σ
    ↑
    │                ●  b/2
    │              ╱   ╲____
    │             ╱         ╲______
    │            ╱                  ╲____
    O━━━━━━━━━━━●──────────────────────────→ λ
                λc   λm
```

### Q34

#### Solution

Avec $C\simeq0{,}26$, la prédiction de Q32 donne

$$
\boxed{\frac{\lambda_m}{\ell}\simeq 8}
$$

Dans le zoom de la figure 8 du PDF, une longueur d'onde s'estime par la distance projetée entre des rapprochements successifs des deux traînées. Cette distance est de plusieurs fois leur séparation transversale apparente. **L'ordre de grandeur est compatible avec la prédiction.** Le cliché est en projection et l'écartement initial $\ell$ n'y est pas étalonné, ce qui limite la comparaison à un ordre de grandeur.

### Q35

#### Solution

Pour $k\ne0$, l'équation modale de Q30 donne

$$
\frac{\zeta_0}{Y_0}=\frac{i\omega}{q}
$$

- **Pour $\lambda<\lambda_c$**, $\omega$ est réelle. Les composantes sont en quadrature et la polarisation est elliptique, de grand axe selon $\mathbf e_y$. Le rapport du petit axe au grand axe est $\sqrt{1-(\lambda/\lambda_c)^2}$. L'ellipse s'aplatit à l'approche du seuil.
- **Pour $\lambda=\lambda_c$**, le mode propre a $\omega=0$ et $\zeta_0=0$. Il représente une déformation stationnaire dirigée selon $\mathbf e_y$. Le système au seuil admet aussi une solution séculaire, avec $\zeta$ constante dans le temps et $Y$ qui varie linéairement.
- **Pour $\lambda>\lambda_c$**, $\omega$ est imaginaire pure. Les composantes sont en phase pour le mode croissant et en opposition de phase pour le décroissant. Chaque mode a une polarisation rectiligne, avec les pentes

$$
\boxed{\frac{\zeta_0}{Y_0}=\pm\sqrt{\left(\frac{\lambda}{\lambda_c}\right)^2-1}}
$$

Le signe plus correspond au mode croissant. Les droites sont inclinées de $\pm45^\circ$ en $\lambda_m$ et tendent vers la verticale quand $\lambda$ augmente. Pour $k=0$ exactement, le mode propre est un déplacement vertical uniforme stationnaire. Une variation uniforme de l'écart peut aussi donner une dérive verticale linéaire dans le repère de Q29.

Dans le plan transverse commun, le déplacement de la ligne 2 est $(-Y,\zeta)$. Sa polarisation est donc la réflexion de celle de la ligne 1 dans le plan médian. Elle parcourt l'ellipse en sens inverse et ses droites ont les pentes opposées.

Dans la limite formelle $\lambda/\lambda_c\to0$, $q\gg b$. L'auto-induction, proportionnelle à $k^2$, domine le terme d'induction mutuelle du modèle. Les deux axes de l'ellipse deviennent égaux et on retrouve la polarisation circulaire de Kelvin. La prévision quantitative du modèle couplé reste soumise à l'approximation de Q27, $\lambda\gg\ell$.

## Bilan

La circulation sur un contour et les symétries donnent le champ d'un tube ou d'une ligne rectiligne. L'image de circulation opposée réalise le glissement à la paroi. Pour les anneaux éloignés, l'auto-propulsion varie comme $\Gamma/R$ et l'induction axiale comme $\Gamma R^2/L^3$. La linéarisation de l'auto-induction engendre des ondes de Kelvin circulaires et dispersives. Le couplage entre deux lignes de circulations opposées introduit une instabilité à grande longueur d'onde et sélectionne, dans le modèle étudié, un maximum de croissance pour $\lambda_m\simeq8\ell$.
