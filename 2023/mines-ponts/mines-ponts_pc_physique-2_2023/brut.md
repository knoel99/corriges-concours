# Mines-Ponts PC — Physique 2 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.2 Astra Max · vitesse non renseignée

## Présentation du sujet

**Planche à voile et vagues** — Épreuve de 4 heures, sans calculatrice. Les deux parties sont indépendantes. La première détermine la vitesse d’une planche à partir des actions de l’air et de l’eau (Q1 à Q14). La seconde construit une onde de gravité à la surface d’un fluide, puis étudie sa propagation vers le rivage (Q15 à Q30).

## Partie I — Étude de la planche à voile

### I.A — Navigation par vent arrière

### Q1
#### Solution

Le calcul demandé en fonction de $v_v$ seul est celui d’une voile fixe, ou d’un vent de vitesse incidente $v_v$ **relative à la voile**. Pendant $\tau$, les molécules qui la frappent occupent initialement un cylindre de base $S$ et de longueur $v_v\tau$. Le nombre de molécules est la masse de ce cylindre divisée par $m$ :

$$\boxed{N=\frac{\rho_a S v_v\tau}{m}}$$

### Q2
#### Solution

Dans le référentiel galiléen de la voile fixe, la quantité de mouvement incidente d’une molécule est $m v_v\hat e_x$. Le transfert est intégral, sans rebond. En négligeant les autres impulsions pendant le choc, la variation de quantité de mouvement de la molécule est $-m v_v\hat e_x$. Par action réciproque, la force **moyenne exercée sur la voile** par cette molécule vaut

$$\boxed{\vec f=\frac{m v_v}{\tau}\hat e_x}$$

La force sur la molécule est opposée ; la loi temporelle de la force pendant le choc n’est pas déterminée.

### Q3
#### Solution

L’impulsion reçue pendant $\tau$ vaut $N m v_v\hat e_x$. En régime de flux constant, la force propulsive est donc

$$\boxed{\vec F=\rho_a S v_v^2\hat e_x}$$

### Q4
#### Solution

Notons $T$ la tête de mât, sommet d’angle $\alpha$, et $B$ le troisième sommet. Les côtés $TO$ et $TB$ ont pour longueur $a$. Ainsi,

$$\boxed{S=\frac{a^2}{2}\sin\alpha}$$

Soit $I$ l’intersection de la verticale de $O$ avec $TB$. Dans le triangle $OTI$, les angles en $O$ et en $T$ valent respectivement $\theta$ et $\alpha$. La loi des sinus donne $TI/a=\sin\theta/\sin(\alpha+\theta)$. Les triangles $OTI$ et $OTB$ ont la même hauteur issue de $O$ relativement à la droite $TB$. L’aire du côté du mât est donc

$$\boxed{S_{\rm mât}=\frac{a^2\sin\alpha}{2}\frac{\sin\theta}{\sin(\alpha+\theta)}}$$

Pour une vue de face avec $T$ à droite, $S'=S_{\rm mât}$. Pour la vue miroir, la partie droite est le triangle $OIB$ et son aire vaut

$$S'=\frac{a^2\sin\alpha}{2}\left(1-\frac{\sin\theta}{\sin(\alpha+\theta)}\right).$$

L’orientation du grisé n’est pas visible dans l’extrait. Dans les deux cas, la poussée surfacique étant uniforme, le partage demandé équivaut à $S_{\rm mât}=S/2$. Il vient $2\sin\theta_d=\sin(\alpha+\theta_d)$, d’où

$$\boxed{\tan\theta_d=\frac{\sin\alpha}{2-\cos\alpha}}$$

Pour $\alpha=60^\circ$, la tangente vaut $1/\sqrt{3}$ : **$\theta_d=30^\circ$, soit $0{,}52\ \mathrm{rad}$.**

### Q5
#### Solution

La composition galiléenne des vitesses donne

$$\boxed{\vec v_{\rm va}=\vec v_v-\vec v_p=(v_v-v_p)\hat e_x}$$

### Q6
#### Solution

Pour $v_p\geq v_v$, le vent apparent est nul ou dirigé vers l’arrière : il ne peut pas compenser la résistance de l’eau. Sur la branche propulsive $0<v_p<v_v$, le bilan horizontal en mouvement uniforme donne, après simplification du facteur $1/2$,

$$\rho_a C_v S(v_v-v_p)^2=\rho_e C_p S_p v_p^2.$$

Notons $\gamma=\sqrt{\rho_e C_pS_p/(\rho_a C_vS)}$. La racine positive donne $v_v-v_p=\gamma v_p$, soit

$$\boxed{v_p=\frac{v_v}{1+\gamma}}$$

**La planche ne dépasse pas le vent en régime uniforme par vent arrière dans ce modèle.**

### I.B — Navigation « au près »

### Q7
#### Solution

On note $\beta_0$ l’angle aigu entre $-\vec v_v$ et $\vec v_p$ : au près, $\vec v_v\cdot\vec v_p=-v_vv_p\cos\beta_0$. Ainsi,

$$v_{\rm va}^2=v_v^2+v_p^2+2v_vv_p\cos\beta_0.$$

Les deux termes ajoutés à $v_v^2$ sont positifs : **$v_{\rm va}>v_v$.**

### Q8
#### Solution

L’accélération est nulle. Le bilan des forces horizontales impose

$$\boxed{\vec F_{\rm res}=-\vec F_{\rm pro}}$$

Les intensités sont égales. **Construction en vue de dessus :** tracer $\overrightarrow{AB}=\vec v_p$ vers l’avant dans la direction du déplacement, qui fait l’angle de dérive avec l’axe de la planche. De $B$, reporter $\overrightarrow{BC}=\vec v_{\rm va}$ dans le sens de la traînée. Alors $\overrightarrow{AC}=\vec v_v$. Au centre des efforts de la voile, $\vec F_{\rm pro}$ est la diagonale construite sur la portance et la traînée. Dans le plan d’action de l’eau, tracer un vecteur de même longueur et de sens opposé à cette diagonale. Il n’est pas en général opposé à $\vec v_p$.

### Q9
#### Solution

Si l’angle de dérive $\beta_e$ était nul, $C_{p,\perp}$ serait nul : la force de l’eau serait uniquement dirigée selon $-\vec v_p$. Il faudrait donc que $\vec F_{\rm pro}$ soit de même direction **et de même sens** que $\vec v_p$. Or

$$\vec v_p\cdot\vec v_{\rm va}=\vec v_p\cdot\vec v_v-v_p^2<0,$$

alors que $\vec F_{\rm pro}\cdot\vec v_{\rm va}\geq0$ : la portance a une projection nulle sur le vent apparent et la traînée une projection positive ou nulle. Pour la propulsion non nulle considérée, l’alignement requis est impossible. **Une composante hydrodynamique latérale est nécessaire, donc $\beta_e\ne0$.**

### Q10
#### Solution

Pour $j=v$ (voile) ou $j=p$ (planche), posons $K_j=\sqrt{C_{j,\parallel}^2+C_{j,\perp}^2}$, les coefficients étant évalués aux angles d’attaque et de dérive respectifs. Par orthogonalité des composantes, l’égalité des intensités s’écrit

$$\rho_a S K_v v_{\rm va}^2=\rho_e S_p K_p v_p^2.$$

En utilisant Q7, on obtient

$$\boxed{v_p^2+v_v^2+2v_pv_v\cos\beta_0=\gamma_1 v_p^2}$$

avec

$$\boxed{\gamma_1=\frac{\rho_e S_p}{\rho_a S}\sqrt{\frac{C_{p,\parallel}^2+C_{p,\perp}^2}{C_{v,\parallel}^2+C_{v,\perp}^2}}}$$

### Q11
#### Solution

En posant $r=v_v/v_p>0$ et $c=\cos\beta_0>0$, la division de (5) par $v_p^2$ donne

$$\boxed{\gamma_1=1+r^2+2rc>1}$$

### Q12
#### Solution

À $c$ fixé, $1+r^2+2rc$ est strictement croissant pour $r>0$. La condition $v_p>v_v$ équivaut à $r<1$, donc à $\gamma_1<2+2c$. Finalement,

$$\boxed{v_p>v_v\quad\Longleftrightarrow\quad \cos\beta_0>\frac{\gamma_1-2}{2}}$$

### Q13
#### Solution

À $\gamma_1$ fixé, la racine positive de l’équation de Q11 est $r=\sqrt{c^2+\gamma_1-1}-c$. Sa dérivée par rapport à $c$ est strictement négative puisque $\gamma_1>1$. Pour un vent donné, $v_p=v_v/r$ est donc maximal pour **le plus petit angle de navigation accessible**. Sur l’intervalle ouvert du sujet, la borne supérieure correspond à $\beta_0\to0^+$ :

$$\boxed{\sup v_p=\frac{v_v}{\sqrt{\gamma_1}-1}}$$

Cette limite du modèle scalaire ne garantit pas la possibilité de naviguer face au vent.

### Q14
#### Solution

À $c$ fixé, $r=\sqrt{c^2+\gamma_1-1}-c$ augmente avec $\gamma_1$. Il faut donc **choisir la plus petite valeur réalisable de $\gamma_1$, nécessairement supérieure à $1$**. Si la seule contrainte était $\gamma_1>1$, la limite $\gamma_1\to1^+$ donnerait $r\to0$ : il n’y aurait pas de maximum fini prédit par (5) seule.

## Partie II — Physique des vagues

### II.A — Les équations de la vague linéaire

### Q15
#### Solution

Dans un volume fixe $\mathrm d\tau$, la masse accumulée pendant $\mathrm dt$ vaut $\partial_t\rho\,\mathrm d\tau\,\mathrm dt$. Sur les faces normales à $x$, la masse entrante moins la masse sortante vaut $-\partial_x(\rho u_x)\,\mathrm d\tau\,\mathrm dt$ au premier ordre. Les faces normales à $z$ apportent le terme analogue et le flux selon $y$ est nul. D’où

$$\boxed{\partial_t\rho+\partial_x(\rho u_x)+\partial_z(\rho u_z)=0}$$

### Q16
#### Solution

En développant les produits, la conservation de la masse devient

$$\frac{\mathrm D\rho}{\mathrm Dt}+\rho(\partial_xu_x+\partial_zu_z)=0.$$

Une particule de fluide incompressible conserve son volume et sa masse, donc sa masse volumique. Le premier terme est nul et $\rho>0$, d’où

$$\boxed{\partial_xu_x+\partial_zu_z=0}$$

### Q17
#### Solution

L’irrotationnalité permet d’écrire $\vec u=\nabla\Phi$. En reportant dans Q16 :

$$\boxed{\Delta\Phi=\partial_{xx}\Phi+\partial_{zz}\Phi=0}$$

### Q18
#### Solution

On prend $z$ vers le haut et le liquide homogène de masse volumique constante, comme le suppose l’écriture en $p/\rho$. Les termes de l’équation d’Euler sont alors tous des gradients :

$$\nabla\left(\partial_t\Phi+\frac{|\vec u|^2}{2}+gz+\frac{p}{\rho}\right)=\vec 0.$$

Dans le domaine fluide connexe, la quantité entre parenthèses est spatialement constante, soit

$$\boxed{\partial_t\Phi+\frac{|\vec u|^2}{2}+gz+\frac p\rho=f(t)}$$

En régime stationnaire, on peut choisir le potentiel indépendant du temps. On retrouve **la relation de Bernoulli** : $p+\rho gz+\rho|\vec u|^2/2$ est constant, ici dans tout l’écoulement irrotationnel.

### Q19
#### Solution

Une particule de surface reste sur la surface matérielle $z-\eta(x,t)=0$. La dérivée particulaire de cette expression est donc nulle à l’interface. Avec $\vec u=\nabla\Phi$, on obtient

$$\boxed{\left.\partial_z\Phi\right|_{z=\eta}=\partial_t\eta+\left.\partial_x\Phi\right|_{z=\eta}\partial_x\eta}$$

### Q20
#### Solution

En l’absence de tension superficielle, la pression est continue à l’interface avec l’atmosphère :

$$\boxed{p(x,\eta(x,t),t)=p_0}$$

En évaluant Q18 à la surface avec $f(t)=p_0/\rho$, les termes de pression s’annulent :

$$\boxed{\eta=-\frac1g\left.\partial_t\Phi\right|_{z=\eta}-\frac{1}{2g}\left.|\vec u|^2\right|_{z=\eta}}$$

### Q21
#### Solution

En substituant $\Phi=X(x,t)Z(z)$ dans l’équation de Laplace, il vient $ZX_{xx}+XZ''=0$. Là où le produit ne s’annule pas, $-X_{xx}/X=Z''/Z$. Le premier membre est indépendant de $z$, le second de $x$ et de $t$ : leur valeur commune est une constante $\mu$. Les équations, prolongées aux zéros par continuité, sont

$$\begin{aligned}
\partial_{xx}X&=-\mu X,\\
Z''&=\mu Z.
\end{aligned}$$

### Q22
#### Solution

Pour $\eta=A\cos(kx-\omega t)$, on a $\partial_t\eta=A\omega\sin(kx-\omega t)$. La condition cinématique linéarisée impose $X(x,t)Z'(0)=\partial_t\eta$. On peut donc normaliser les deux facteurs en prenant

$$\boxed{X(x,t)=\sin(kx-\omega t)}$$

$$\boxed{Z'(0)=A\omega}$$

L’équation horizontale donne alors $\mu=k^2$.

### Q23
#### Solution

La solution de $Z''=k^2Z$ s’écrit $Z=D\cosh[k(z+H)]+E\sinh[k(z+H)]$. L’imperméabilité au fond donne $Z'(-H)=kE=0$. À la surface, Q22 impose $Dk\sinh(kH)=A\omega$. Ainsi,

$$\boxed{Z(z)=\frac{A\omega}{k}\frac{\cosh[k(z+H)]}{\sinh(kH)}}$$

La constante demandée est **$\zeta=A\omega/k$** ; le potentiel est ce profil multiplié par $\sin(kx-\omega t)$.

### Q24
#### Solution

La condition dynamique linéarisée est $\partial_t\Phi(x,0,t)=-g\eta(x,t)$. En identifiant les coefficients de $\cos(kx-\omega t)$, on trouve $\omega Z(0)=gA$. Or $Z(0)=(A\omega/k)\coth(kH)$. Par conséquent,

$$\boxed{\omega^2=gk\tanh(kH)}$$

### Q25
#### Solution

Une phase constante vérifie $kx-\omega t=\mathrm{cste}$. Sa vitesse de propagation pour $k,\omega>0$ est

$$\boxed{v_\varphi=\frac{\omega}{k}=\sqrt{\frac{g}{k}\tanh(kH)}}$$

- **Eau peu profonde**, $kH\ll1$ : $\tanh(kH)\simeq kH$ donne $v_\varphi\simeq\sqrt{gH}$. Il n’y a pas de dispersion à cet ordre.
- **Eau profonde**, $kH\gg1$ : $\tanh(kH)\simeq1$ donne $v_\varphi\simeq\sqrt{g/k}$. La profondeur n’intervient plus ; les grandes longueurs d’onde se propagent plus vite que les petites.

### Q26
#### Solution

À profondeur fixée, la dérivation de la relation de dispersion donne

$$v_g=\frac{\mathrm d\omega}{\mathrm dk}=\frac{g}{2\omega}\left(\tanh(kH)+\frac{kH}{\cosh^2(kH)}\right).$$

En utilisant Q24 et $\sinh(2x)=2\sinh x\cosh x$, il vient

$$\boxed{v_g=\frac{v_\varphi}{2}\left(1+\frac{2kH}{\sinh(2kH)}\right)}$$

Ainsi **$n=2$**. Pour $x>0$, $0<x/\sinh x<1$ ; ce quotient tend vers $1$ en zéro et vers $0$ à l’infini. Les valeurs limites de **$v_g/v_\varphi$ sont $1$ en eau peu profonde et $1/2$ en eau profonde**.

### Q27
#### Solution

Quitte à échanger les indices, prenons $k_2>k_1>0$ ; alors $\omega_2>\omega_1$ d’après Q26. La linéarité permet d’ajouter les déplacements de surface. L’identité de somme des cosinus donne

$$\boxed{\eta=2A\cos(kx-\omega t)\cos(k'x-\omega't)}$$

avec

$$\begin{aligned}
k&=(k_2-k_1)/2,\\
\omega&=(\omega_2-\omega_1)/2,\\
k'&=(k_2+k_1)/2,\\
\omega'&=(\omega_2+\omega_1)/2.
\end{aligned}$$

À $t=0$, la porteuse de période spatiale $\lambda'=2\pi/k'$ est modulée par $2A\cos(kx)$ de période $\lambda=2\pi/k$. Voici un tracé par points du profil, avec $\lambda=8\lambda'$ uniquement pour l’illustration :

```text
 2A |*                           *       *                           *
    | *      *                    *     *                    *      *
    |       * *          *      *         *      *          * *
    |                   * *                     * *
  0 |--*---*---*---*****---*---*---*---*---*---*---*****---*---*---*--> x
    |           * *                                     * *
    |     *      *          * *             * *          *      *
    |   *                    *      * *      *                    *
-2A |    *                           *                           *
     |<- λ'->|
     |<----------------------------- λ ----------------------------->|
```

Les nœuds de modulation, où les deux courbes enveloppes se rejoignent, sont distants de $\lambda/2$.

### II.B — De l’influence du fond

### Q28
#### Solution

Les pointillés orthogonaux à $\vec k$ sont des **fronts d’onde** : à un instant donné, la phase y est constante. À $x=0$, la continuité de la hauteur impose pour tous $y,t$

$$A_1\cos(k_{1y}y-\omega t)=A_2\cos(k_{2y}y-\omega t).$$

L’égalité des amplitudes temporelles, puis celle des phases pour tout $y$, donnent $A_1=A_2$ et $k_{1y}=k_{2y}$. Ainsi,

$$\boxed{k_1\sin i_1=k_2\sin i_2}$$

En eau peu profonde, $k_j\simeq\omega/\sqrt{gH_j}$. Dans cette approximation, hors incidence normale,

$$\boxed{\frac{\sin i_1}{\sin i_2}=\sqrt{\frac{H_1}{H_2}}}$$

La fonction demandée est $f(s)=\sqrt{s}$. La relation sans quotient reste valable à incidence normale.

### Q29
#### Solution

Pour des lignes d’égale profondeur parallèles, l’application locale de Q28 conserve $\sin i/\sqrt H$. Lorsque $H$ diminue, $\sin i$ diminue. **La direction de propagation se rapproche de la normale aux lignes d’égale profondeur ; les fronts d’onde tendent à s’aligner sur le rivage si ces lignes suivent la côte.**

### Q30
#### Solution

À incidence normale, en régime établi, sans réflexion ni dissipation, la puissance moyenne traversant une même largeur $\mathrm dy$ est conservée. Les facteurs $\rho g\,\mathrm dy/2$ se simplifient et l’on obtient $A_1^2v_{g1}=A_2^2v_{g2}$, soit

$$\boxed{\frac{A_2}{A_1}=\sqrt{\frac{v_{g1}}{v_{g2}}}}$$

En eau peu profonde $v_g\simeq\sqrt{gH}$, donc $A_2/A_1\simeq(H_1/H_2)^{1/4}$. **L’amplitude augmente vers le rivage** dans ce régime.

Pour une marche brutale, ce résultat et $A_1=A_2$ de Q28 sont incompatibles si les vitesses de groupe diffèrent. On ne peut pas raccorder seulement une onde incidente et une onde transmise en conservant à la fois la hauteur et le flux d’énergie : il faut en général une onde réfléchie. Pour une profondeur variant lentement, le bilan de flux décrit au contraire une onde progressive dont l’amplitude varie avec la position.

## Bilan

Par vent arrière, la propulsion s’annule lorsque la vitesse de la planche rejoint celle du vent. Au près, la portance de la voile et l’appui latéral de l’eau permettent un autre équilibre. Pour les vagues, les deux conditions à la surface déterminent ensemble la relation de dispersion. Vers le rivage, c’est la continuité de phase qui détermine la direction et le transport d’énergie qui gouverne l’évolution de l’amplitude.
