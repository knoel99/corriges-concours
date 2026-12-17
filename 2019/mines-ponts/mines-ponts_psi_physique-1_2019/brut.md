# Mines-Ponts PSI — Physique 1 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

**Physique en arctique** — Épreuve de trois heures, sans calculatrice, en deux parties indépendantes. La partie I étudie le champ magnétique terrestre à l'aide d'une boussole, puis son action sur les particules du vent solaire. La partie II traite du mouvement d'un traîneau et de la croissance hivernale de la banquise. Les applications numériques sont données avec au plus deux chiffres significatifs.

## Partie I — Pôles géographiques et magnétiques

### I.A — Boussole, champ géomagnétique et dipôle central

### Q1
#### Solution

Soit $\vec B_h$ la projection horizontale du champ et $\psi$ l'angle orienté de $\vec B_h$ vers le moment $\vec m$ de l'aiguille. Celle-ci étant horizontale, son énergie potentielle est

$$E_p=-mB_h\cos\psi.$$

Pour $B_h\ne 0$, l'énergie est minimale en $\psi=0$ : **l'aiguille indique le nord magnétique local, direction de $\vec B_h$, et cet équilibre est stable**. L'équilibre opposé, $\psi=\pi$, est instable. Si $B_h=0$, aucune orientation horizontale n'est privilégiée.

### Q2
#### Solution

La composante verticale du couple $\vec m\times\vec B$ vaut $-mB_h\sin\psi$. En négligeant les faibles frottements et en linéarisant pour les petites oscillations, on obtient

$$I\ddot\psi+mB_h\psi=0.$$

La pseudo-période est alors assimilable à la période propre $2\pi\sqrt{I/(mB_h)}$. On mesure ainsi **la norme de la composante horizontale** :

$$\boxed{B_h\simeq\frac{4\pi^2 I}{m\tau_{\rm osc}^2}}$$

La composante verticale ne produit pas de couple autour de l'axe du pivot.

### Q3
#### Solution

Sur la sphère terrestre, $\vec M\cdot\vec e_r=M_0\cos\theta$. En remplaçant $\vec e_z$ par $\cos\theta\,\vec e_r-\sin\theta\,\vec e_\theta$ dans le champ du dipôle, on trouve

$$\boxed{\vec B(R_T,\theta)=\frac{\mu_0 M_0}{4\pi R_T^3}\left(2\cos\theta\,\vec e_r+\sin\theta\,\vec e_\theta\right)}$$

La composante azimutale est nulle.

### Q4
#### Solution

À l'équateur, $\vec e_\theta$ est dirigé vers le sud, alors que $\vec B$ est dirigé vers le nord. Ainsi $M_0<0$. Avec $R_T=6{,}4\times10^6\ \mathrm m$, on obtient

$$M_0=-\frac{4\pi R_T^3B_E}{\mu_0},$$

$$\boxed{M_0\simeq-7{,}9\times10^{22}\ \mathrm{A\,m^2}}$$

Au pôle nord, le champ vaut $-2B_E\vec e_r$ : il est **vertical et entre dans le sol**. Au pôle sud, il vaut $+2B_E\vec e_r$ : il est **vertical et sort du sol**. Les deux vecteurs sont dirigés selon $-\vec e_z$ et ont la même norme :

$$\boxed{B_{\rm pôle}=2B_E=6{,}0\times10^{-5}\ \mathrm T}$$

### Q5
#### Solution

Hors des pôles, le nord local est porté par $-\vec e_\theta$. En fonction de la latitude, les composantes du champ sont $B_h=B_E\cos\lambda$ et $B_r=-2B_E\sin\lambda$. Avec la convention de l'énoncé, positive vers le haut,

$$\boxed{\tan D=-2\tan\lambda}$$

Ainsi $D=-\arctan(2\tan\lambda)$ pour $-\pi/2<\lambda<\pi/2$. **L'angle est négatif dans l'hémisphère nord.** La courbe est impaire, décroissante, de pente $-2$ à l'équateur ; ses valeurs aux pôles sont des limites.

```text
  D
 +π/2  o··             │
          ·····        │
               ···     │
                  ··   │
                    ·· │
    0  ────────────────●────────────────→ λ
                       │ ··
                       │   ··
                       │     ···
                       │        ·····
 −π/2                  │             ··o
       −π/2            0              +π/2
```

Près des pôles, $B_h$ tend vers zéro : le couple de rappel devient très faible et des perturbations suffisent à dévier l'aiguille. **Une boussole horizontale seule ne distingue pas les deux hémisphères** : à deux latitudes opposées, $B_h$ est identique ; c'est $B_r$ qui change de signe.

### I.B — Aurores polaires

### Q6
#### Solution

La force de Lorentz $q\vec v\times\vec B_0$ est orthogonale à $\vec v$ : sa puissance est nulle et la norme de la vitesse est constante. Sur le cercle de rayon $r$, la projection radiale de la dynamique donne

$$-mr\dot\theta^2=-qB_0r\dot\theta.$$

Pour le mouvement non immobile,

$$\boxed{\dot\theta=\frac{qB_0}{m}}$$

La pulsation cyclotron positive est $\omega_c=|q|B_0/m$. Vu depuis les $z$ positifs, **le sens est direct pour $q>0$ et rétrograde pour $q<0$**, puisque le champ est dirigé selon $-\vec e_z$.

### Q7
#### Solution

Orientons la normale de la boucle selon $+\vec e_z$. Le courant algébrique vaut $i=q\dot\theta/(2\pi)$, donc

$$\vec M=i\pi r^2\vec e_z=\frac{qr^2\dot\theta}{2}\vec e_z.$$

Comme $qB_0=m\dot\theta$,

$$\begin{aligned}
-\vec M\cdot\vec B_0
&=\frac{qr^2\dot\theta B_0}{2}\\
&=\frac12 mr^2\dot\theta^2.
\end{aligned}$$

On a bien $\boxed{E_c=-\vec M\cdot\vec B_0}$. Le moment de la boucle est opposé au champ, quel que soit le signe de $q$. Cette énergie est celle du mouvement circulaire, donc du mouvement **transverse** au champ.

### Q8
#### Solution

Près du pôle nord, $\vec e_z$ pointe vers l'extérieur. Le champ $\vec B_0$ est dirigé **vers le sol** et le moment $\vec M$ **vers l'extérieur**. Le module $B_0$ augmente quand le proton descend, donc $G_m=\mathrm dB_0/\mathrm dz<0$. Comme $M_z>0$,

$$\boxed{\vec F=-M_zG_m\,\vec e_z\ \text{est dirigée vers l'extérieur}}$$

Le mouvement d'approche, pour lequel $v_z<0$, est donc **freiné dans sa composante axiale**. Il ne s'agit pas d'une dissipation d'énergie cinétique totale : la force magnétique microscopique ne travaille pas.

### Q9
#### Solution

L'équation de Maxwell est $\operatorname{div}\vec B=0$. Si $\vec B=-B_0(z)\vec e_z$ dans tout un volume, sa divergence vaut $-G_m$ : **ce champ strictement unidimensionnel est incompatible avec $G_m\ne 0$**.

L'écriture est en revanche admissible **sur l'axe** du dipôle. Hors de l'axe existent des composantes transverses ; le tube de champ se resserre vers le pôle, ce qui permet l'augmentation de $B_0$ à flux constant.

### Q10
#### Solution

Comptons $z$ depuis le centre de la Terre sur l'axe nord. Le champ dipolaire y a pour module $B_0(z)=2B_E(R_T/z)^3$. Par dérivation,

$$G_m(z)=-\frac{3B_0(z)}{z}.$$

Au voisinage immédiat du pôle,

$$\boxed{G_m(R_T)=-\frac{6B_E}{R_T}\simeq-2{,}8\times10^{-11}\ \mathrm{T\,m^{-1}}}$$

D'après Q7, $M_z=E_c/B_0$. L'énergie donnée vaut $0{,}50\ \mathrm{keV}=8{,}0\times10^{-17}\ \mathrm J$. L'accélération **axiale moyenne** est donc

$$a_z=-\frac{E_c}{m_p}\frac{G_m}{B_0},$$

$$\boxed{a_z(R_T)=\frac{3E_c}{m_pR_T}\simeq 2{,}2\times10^4\ \mathrm{m\,s^{-2}}}$$

Elle est dirigée vers le haut et vaut environ $2\times10^3$ fois $g_0$. **La pesanteur est négligeable dans ce bilan** ; le freinage magnétique peut conduire à une réflexion si la vitesse axiale s'annule avant l'arrivée dans l'atmosphère.

## Partie II — La glace de la banquise

### II.A — Un traîneau sur la glace

### Q11
#### Solution

Isolons un brin tendu $AB$, sans action répartie. Sa masse étant négligeable, les forces appliquées à ses extrémités vérifient $\vec F_A+\vec F_B=\vec 0$. Le bilan des moments en $A$ donne également

$$\overrightarrow{AB}\times\vec F_B=\vec 0.$$

**Les deux forces sont donc opposées, de même intensité et portées par la corde.** Par action et réaction, le brin transmet cette même tension d'une extrémité à l'autre.

### Q12
#### Solution

La traction est prise parallèle à la piste. En montée, la réaction normale vaut $N=Mg\cos\alpha$. Sur l'axe orienté vers le haut de la pente, le poids et le frottement s'opposent tous deux au mouvement :

$$M\dot v=F-Mg\sin\alpha-\mu_d Mg\cos\alpha.$$

On retrouve l'équation horizontale $M\dot v=F-\mu'_d Mg$ avec

$$\boxed{\mu'_d=\mu_d\cos\alpha+\sin\alpha}$$

Au premier ordre en la faible pente $\alpha$, exprimée en radians, $\mu'_d\simeq\mu_d+\alpha$.

### Q13
#### Solution

À l'arrêt et à l'horizontale, la traction vaut $F_0$ et l'adhérence peut la compenser jusqu'à $\mu_s Mg$. Le seuil est

$$\boxed{F_{0,\rm seuil}=\mu_s Mg\simeq3{,}9\times10^2\ \mathrm N}$$

Au seuil, l'équilibre est limite ; il faut le dépasser pour imposer le démarrage.

### Q14
#### Solution

Après le démarrage, $M\dot v=F_0-\beta v-\mu_d Mg$. En régime stationnaire, $F_0-\mu_d Mg=\beta v_0$. Avec $v(0)=0$, la solution est

$$v(t)=v_0\left(1-\exp\left[-\frac{\beta t}{M}\right]\right).$$

À $t_1$, l'écart relatif restant est $1/20$, donc $\exp(-\beta t_1/M)=1/20$. Il vient

$$\boxed{\beta=\frac{M\ln 20}{t_1}\simeq3{,}0\times10^2\ \mathrm{kg\,s^{-1}}}$$

$$\boxed{F_0=\beta v_0+\mu_d Mg\simeq1{,}1\times10^3\ \mathrm N}$$

Cette force à vitesse nulle dépasse bien le seuil de Q13.

### Q15
#### Solution

Soient $\vec t$ la tangente dans le sens du mouvement et $\vec n$ la normale vers $O$. La vitesse est constante en norme, mais l'accélération est $(v_0^2/R)\vec n$. Le frottement vaut $-\mu_d Mg\,\vec t$. La tension exercée sur le traîneau est donc

$$\boxed{\vec T=\mu_d Mg\,\vec t+\frac{Mv_0^2}{R}\vec n}$$

Sa norme et son angle avec la tangente sont

$$\boxed{T=M\sqrt{(\mu_d g)^2+\left(\frac{v_0^2}{R}\right)^2}}$$

$$\boxed{\theta=\arctan\left(\frac{v_0^2}{\mu_d gR}\right)}$$

L'angle est pris vers l'intérieur du virage. Il s'agit de la **traction requise** : pour $R$ fini, elle dépasse la traction de ligne droite $F_0-\beta v_0$. Si l'on impose aux chiens la même vitesse $v_0$ et la même loi d'effort, cette traction de ligne droite ne suffit pas.

### II.B — Croissance hivernale de l'épaisseur de glace

### Q16
#### Solution

Notons $j_g$ la densité de flux thermique orientée vers le haut. Sur une tranche de glace d'épaisseur $\delta z$, le bilan de puissance, sans source interne, donne

$$\rho_g c_g S\delta z\,\partial_t T_g=S\big[j_g(z,t)-j_g(z+\delta z,t)\big]$$

au premier ordre en $\delta z$. La loi de Fourier est $j_g=-\lambda_g\partial_z T_g$. À la limite $\delta z\to0$,

$$\boxed{\rho_g c_g\,\partial_t T_g=\lambda_g\,\partial_z^2T_g}$$

### Q17
#### Solution

Posons $a_g=\lambda_g/(\rho_g c_g)$, diffusivité thermique de la glace. En comparant les ordres de grandeur des deux membres de l'équation de diffusion, on trouve

$$\boxed{\Delta t_{\rm diff}\sim\frac{(\Delta z)^2}{a_g}=\frac{\rho_g c_g(\Delta z)^2}{\lambda_g}}$$

À l'échelle de toute la couche, le transitoire doit avoir eu le temps de s'amortir : on attend un temps grand devant $z_g^2/a_g$ après une perturbation. Ensuite, **le temps de variation de l'épaisseur ou des conditions aux limites doit rester grand devant ce temps de diffusion**. Pour la seule variation d'épaisseur, cela s'écrit $z_g|\dot z_g|\ll a_g$.

### Q18
#### Solution

Pour une puissance thermique $P$ orientée du bas vers le haut, la résistance d'une couche est $R=(T_{\rm bas}-T_{\rm haut})/P$. En régime quasi-stationnaire, le profil y est affine et la loi de Fourier donne $R=L/(\lambda S)$ pour une épaisseur $L$. Ainsi,

$$\boxed{R_g=\frac{z_g}{\lambda_g S}}$$

$$\boxed{R_e=\frac{e}{\lambda_e S}}$$

Ces résistances sont en $\mathrm{K\,W^{-1}}$.

### Q19
#### Solution

La puissance cédée à l'air vaut $P_i=hS(T_s-T_2)$. Par définition de la résistance de l'interface,

$$\boxed{R_i=\frac{T_s-T_2}{P_i}=\frac{1}{hS}}$$

### Q20
#### Solution

Les températures jouent le rôle des potentiels, les puissances thermiques celui des courants. L'eau apporte à la base de la glace la puissance $P_e=(T_1-T_0)/R_e$. La même puissance $P_{\rm haut}$ traverse successivement la glace et l'interface air-glace :

$$P_{\rm haut}=\frac{T_0-T_2}{R_g+R_i}.$$

Pendant $\mathrm dt$, la masse solidifiée est $\rho_g S v_g\,\mathrm dt$. Elle libère de la chaleur au nœud de température $T_0$, d'où le **courant injecté** :

$$\boxed{\Phi=\rho_g l_f S v_g}$$

Le bilan au nœud est $\boxed{P_{\rm haut}=P_e+\Phi}$. On retrouve donc $R_e$ entre $T_1$ et ce nœud, puis $R_g$ et $R_i$ en série jusqu'à $T_2$, avec une injection de puissance à la jonction eau-glace.

### Q21
#### Solution

**Les deux entrées d'un amplificateur linéaire intégré idéal en régime linéaire** vérifient $V_+=V_-$ sans absorber de courant. Il faut une contre-réaction négative et une sortie non saturée. Par exemple, dans un suiveur, l'entrée $+$ reçoit la référence ; la sortie, reliée à l'entrée $-$, porte le nœud asservi au potentiel de référence. Le courant éventuel est fourni par la sortie, non par les entrées.

Dans l'analogie thermique, **la coexistence à l'équilibre local de l'eau pure et de la glace, à pression fixée, impose la température de fusion $T_0$**. Le changement d'état libère de la chaleur sans décaler cette température : l'écart avec la référence $T_0$ reste nul.

### Q22
#### Solution

Le bilan de Q20, divisé par $S$, donne l'équation complète :

$$\boxed{\rho_g l_f\dot z_g=\frac{T_0-T_2}{z_g/\lambda_g+1/h}-\frac{T_1-T_0}{e/\lambda_e}}$$

Par hypothèse, $e/\lambda_e\gg z_g/\lambda_g+1/h$. De plus, $T_1-T_0<T_0-T_2$ : l'apport thermique de l'eau est négligeable devant la puissance évacuée vers l'air. En posant $\Delta T=T_0-T_2$, l'équation réduite devient

$$\left(z_g+\frac{\lambda_g}{h}\right)\dot z_g=\frac{\lambda_g\Delta T}{\rho_g l_f}.$$

Comme $z_g(0)=0$, l'intégration donne

$$z_g^2+\frac{2\lambda_g}{h}z_g=\frac{2\lambda_g\Delta T}{\rho_g l_f}\,t.$$

La loi demandée est donc

$$\boxed{\tau_g\big[\ell_g z_g(t)+z_g^2(t)\big]=\ell_g^2 t}$$

avec

$$\boxed{\ell_g=\frac{2\lambda_g}{h}}$$

$$\boxed{\tau_g=\frac{2\rho_g l_f\lambda_g}{h^2(T_0-T_2)}}$$

### Q23
#### Solution

La racine positive du trinôme donne

$$\boxed{z_g(t)=\frac{\ell_g}{2}\left(\sqrt{1+\frac{4t}{\tau_g}}-1\right)}$$

La courbe part de l'origine, est croissante et concave. Voici des points de son tracé en variables réduites :

| $t/\tau_g$ | $0$ | $3/4$ | $2$ | $6$ | $12$ |
|---|---:|---:|---:|---:|---:|
| $z_g/\ell_g$ | $0$ | $1/2$ | $1$ | $2$ | $3$ |

- **Au début**, pour $t\ll\tau_g$, la résistance de l'interface air-glace domine. La puissance extraite est presque constante et la croissance est linéaire :
  $$z_g(t)\sim\frac{h(T_0-T_2)}{\rho_g l_f}\,t.$$
- **Ensuite**, pour $t\gg\tau_g$ dans le domaine de l'approximation de Q22, la résistance de la glace domine. La croissance ralentit :
  $$z_g(t)\sim\sqrt{\frac{2\lambda_g(T_0-T_2)}{\rho_g l_f}\,t}.$$

La pente tend vers zéro dans la loi réduite, sans que celle-ci présente de palier d'épaisseur.

## Bilan

La boussole mesure le champ horizontal, qui s'annule aux pôles alors même que le champ total y est maximal. Le gradient du champ dipolaire peut freiner la progression axiale des protons beaucoup plus fortement que la pesanteur. Sur la glace, le seuil d'adhérence et la force nécessaire en virage relèvent de bilans de forces distincts. Enfin, le bilan de chaleur latente explique le passage d'une croissance à vitesse constante à une croissance en $\sqrt t$ lorsque la glace elle-même devient la principale résistance thermique.
