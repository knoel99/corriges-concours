# Mines-Ponts PC — Physique 2 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L’épreuve « Physique en arctique » comporte 24 questions en trois parties indépendantes, à traiter en 4 h sans calculatrice. La première relie les indications d’une boussole au champ d’un dipôle terrestre. La deuxième étudie le mouvement d’un traîneau, puis la croissance de la banquise par solidification. La troisième détermine le profil de vitesse d’un océan polaire soumis aux effets de viscosité et de Coriolis.

## Partie I — Pôles géographiques et magnétiques

### Q1
#### Solution

Soit $B_H$ la norme de la projection horizontale du champ et $\psi$ l’angle orienté de cette projection vers l’aiguille. L’aiguille restant horizontale, son énergie potentielle est

$$E_p=-mB_H\cos\psi.$$

Pour $B_H>0$, l’orientation $\psi=0$ minimise cette énergie : **l’aiguille indique le nord magnétique local et cet équilibre est stable**. L’orientation opposée, $\psi=\pi$, est aussi un équilibre, mais instable. Si $B_H=0$, aucune orientation horizontale n’est privilégiée.

### Q2
#### Solution

Le moment du couple magnétique autour du pivot est $-mB_H\sin\psi$. En négligeant le faible frottement et en linéarisant au voisinage de l’équilibre stable, on obtient

$$I\ddot\psi+mB_H\psi=0.$$

La pseudo-période mesurée est alors voisine de la période propre $2\pi\sqrt{I/(mB_H)}$. On mesure donc **la composante horizontale en norme** :

$$\boxed{B_H\simeq\frac{4\pi^2 I}{m\tau_{\mathrm{osc}}^2}}$$

Si l’amortissement n’était pas négligeable, la pseudo-période seule ne suffirait pas à une détermination exacte.

### Q3
#### Solution

On a $\vec e_z=\cos\theta\,\vec e_r-\sin\theta\,\vec e_\theta$. En substituant cette décomposition dans le champ dipolaire, proportionnel à $3(\vec M\cdot\vec e_r)\vec e_r-\vec M$, on trouve à la surface

$$\boxed{\vec B(R_T,\theta)=\frac{\mu_0 M_0}{4\pi R_T^3}\left(2\cos\theta\,\vec e_r+\sin\theta\,\vec e_\theta\right)}$$

La composante azimutale est nulle ; le champ est indépendant de la longitude.

### Q4
#### Solution

À l’équateur, $\vec e_\theta$ pointe vers le sud, alors que le champ vaut $-B_E\vec e_\theta$. Le moment algébrique est donc négatif :

$$\boxed{M_0=-\frac{4\pi R_T^3 B_E}{\mu_0}}$$

Avec $R_T=6{,}4\times10^6\ \mathrm m$, on obtient $M_0\simeq-7{,}9\times10^{22}\ \mathrm{A\,m^2}$.

Aux deux pôles, la norme est **$2B_E=6{,}0\times10^{-5}\ \mathrm T$**. Au pôle situé au nord géographique, $\vec B=-2B_E\vec e_r$ est vertical **vers le sol** ; au pôle situé au sud géographique, $\vec B=+2B_E\vec e_r$ est vertical **vers le ciel**.

### Q5
#### Solution

Hors des pôles, le nord horizontal est $\vec e_N=-\vec e_\theta$. Avec $\theta=\pi/2-\lambda$, les composantes verticale ascendante et horizontale vers le nord sont

$$\begin{aligned}
B_r&=-2B_E\sin\lambda,\\
B_H&=B_E\cos\lambda.
\end{aligned}$$

L’angle de l’énoncé est compté positivement vers le haut. Ainsi $\tan D=B_r/B_H$, d’où

$$\boxed{D(\lambda)=-\arctan(2\tan\lambda)}$$

**$D$ est négatif dans l’hémisphère nord.** La courbe est impaire, décroissante et plus pentue à l’équateur qu’au voisinage des pôles. Points de tracé, les extrémités étant prises par continuité :

| Latitude $\lambda$ | $-90^\circ$ | $-45^\circ$ | $0^\circ$ | $45^\circ$ | $90^\circ$ |
|---|---:|---:|---:|---:|---:|
| $D$ | $90^\circ$ | $63^\circ$ | $0^\circ$ | $-63^\circ$ | $-90^\circ$ |

Près d’un pôle, $B_H$ tend vers zéro : le couple de rappel devient très faible et une perturbation suffit à fausser l’orientation. Au pôle même, le nord magnétique horizontal n’est pas défini. **Une boussole à pivot vertical ne distingue pas les deux hémisphères** : à des latitudes opposées, elle est soumise au même champ horizontal en norme, dirigé vers le nord dans les deux cas. Il faudrait mesurer le signe de la composante verticale.

## Partie II — La glace de la banquise

### II.A — Un traîneau sur la glace

### Q6
#### Solution

Isolons un brin tendu $AB$, sans action répartie ni couple appliqué. Sa masse et son inertie étant négligeables, les forces d’extrémité vérifient

$$\begin{aligned}
\vec T_A+\vec T_B&=\vec 0,\\
\overrightarrow{AB}\times\vec T_B&=\vec 0.
\end{aligned}$$

La seconde relation est le bilan des moments en $A$. **Les deux forces sont opposées, de même norme et portées par la corde** : le brin transmet la tension.

### Q7
#### Solution

On prend la traction parallèle à la piste. La réaction normale vaut $N=Mg\cos\alpha$. Dans le sens de la montée, le poids et le frottement ont tous deux une projection négative :

$$M\dot v=F-Mg\sin\alpha-\mu_d Mg\cos\alpha.$$

On retrouve l’équation horizontale $M\dot v=F-\mu'_dMg$ avec

$$\boxed{\mu'_d=\mu_d\cos\alpha+\sin\alpha}$$

Au premier ordre en $\alpha$ exprimé en radians, $\mu'_d\simeq\mu_d+\alpha$.

### Q8
#### Solution

À l’arrêt, la traction est $F_0$ et le frottement statique peut la compenser jusqu’à $\mu_s Mg$. Le seuil de démarrage est donc

$$\boxed{F_{0,\mathrm{seuil}}=\mu_s Mg\simeq3{,}9\times10^2\ \mathrm N}$$

Il faut dépasser ce seuil pour garantir le démarrage ; l’égalité correspond à la limite d’adhérence.

### Q9
#### Solution

Après le départ, sur piste horizontale, $M\dot v+\beta v=F_0-\mu_d Mg$. La solution issue du repos est

$$v(t)=v_0\left(1-e^{-\beta t/M}\right),$$

où l’équilibre des forces à la vitesse limite impose $F_0-\beta v_0=\mu_d Mg$. À $t_1$, l’écart relatif restant vaut $1/20$, donc $e^{-\beta t_1/M}=1/20$. Il vient

$$\boxed{\beta=\frac{M\ln 20}{t_1}}$$

$$\boxed{F_0=\beta v_0+\mu_d Mg}$$

Numériquement, $\beta\simeq3{,}0\times10^2\ \mathrm{kg\,s^{-1}}$ et $F_0\simeq1{,}1\times10^3\ \mathrm N$. Le seuil de Q8 est franchi.

### Q10
#### Solution

Soient $\vec t$ la tangente orientée dans le sens du mouvement et $\vec n$ la normale dirigée vers le centre. Le frottement vaut $-\mu_d Mg\vec t$ et l’accélération vaut $(v_0^2/R)\vec n$. La tension horizontale exercée sur le traîneau doit donc être

$$\boxed{\vec T=\mu_d Mg\,\vec t+\frac{Mv_0^2}{R}\,\vec n}$$

Sa norme et l’angle vers l’intérieur, mesuré depuis la tangente, sont donnés par

$$\begin{aligned}
T&=M\sqrt{(\mu_d g)^2+(v_0^2/R)^2},\\
\theta&=\arctan\left(\frac{v_0^2}{R\mu_d g}\right).
\end{aligned}$$

Pour $R$ fini, cette norme dépasse la traction en ligne droite. Si l’on imposait aussi aux **chiens** la vitesse $v_0$ et exactement la loi $F_0-\beta v_0$ de Q9, l’effort disponible serait insuffisant : le résultat ci-dessus est l’effort **requis** pour le virage prescrit.

### II.B — Croissance hivernale de l’épaisseur de glace

### Q11
#### Solution

On oriente le flux thermique vers les $z$ croissants. Sa densité dans la glace est $j_g=-\lambda_g\partial_z T_g$. Le bilan d’énergie d’une tranche de section $S$ et d’épaisseur $\delta z$, sans source interne, s’écrit au premier ordre

$$\rho_g c_g S\delta z\,\partial_t T_g=S\left[j_g(z,t)-j_g(z+\delta z,t)\right].$$

Après division par $S\delta z$ et passage à la limite :

$$\boxed{\rho_g c_g\,\partial_t T_g=\lambda_g\,\partial_z^2 T_g}$$

### Q12
#### Solution

Avec la diffusivité $a_g=\lambda_g/(\rho_g c_g)$, l’équilibre des ordres de grandeur dans l’équation de diffusion donne

$$\boxed{\Delta t_{\mathrm{diff}}\sim\frac{(\Delta z)^2}{a_g}}$$

Pour toute la couche, il faut laisser passer le transitoire de durée caractéristique $z_g^2/a_g$. Par « évolutions assez lentes », il faut entendre que les conditions aux limites et l’épaisseur changent peu sur cette durée. En particulier,

$$\frac{z_g^2}{a_g}\ll\frac{z_g}{|\dot z_g|}.$$

Le profil thermique est alors quasi stationnaire à chaque épaisseur instantanée, et non rigoureusement indépendant du temps.

### Q13
#### Solution

Une résistance thermique est le quotient de la chute de température dans le sens du transfert par la puissance thermique traversant la couche. En régime quasi stationnaire unidimensionnel, le profil est linéaire et la loi de Fourier donne, pour une couche d’épaisseur $L$, $R=L/(\lambda S)$. Ainsi

$$\boxed{R_g=\frac{z_g(t)}{\lambda_g S}}$$

$$\boxed{R_e=\frac{e}{\lambda_e S}}$$

Ces résistances s’expriment en $\mathrm{K\,W^{-1}}$.

### Q14
#### Solution

La puissance cédée à l’air vaut $P_i=hS(T_s-T_2)$. La résistance correspondante est

$$\boxed{R_i=\frac{T_s-T_2}{P_i}=\frac{1}{hS}}$$

### Q15
#### Solution

Au nœud eau-glace, à $T_0$, arrive depuis l’eau la puissance $P_e=(T_1-T_0)/R_e$. Dans le temps $\mathrm dt$, la masse solidifiée est $\rho_g S\dot z_g\,\mathrm dt$. La chaleur latente libérée équivaut à un **générateur de courant injectant au nœud** la puissance

$$\boxed{\Phi=\rho_g S l_f v_g}$$

Vers l’air, $R_g$ et $R_i$ sont en série, avec le nœud intermédiaire à $T_s$. Le bilan au front de solidification est la loi des nœuds du circuit équivalent :

$$\boxed{\frac{T_0-T_2}{R_g+R_i}=\frac{T_1-T_0}{R_e}+\Phi}$$

### Q16
#### Solution

**Les deux entrées d’un amplificateur opérationnel idéal en régime linéaire avec contre-réaction négative** vérifient $V_+=V_-$ sans courants d’entrée. On peut mettre l’entrée non inverseuse à la référence, l’entrée inverseuse au nœud à régler, et reboucler la sortie de sorte qu’elle corrige l’écart.

Thermiquement, le nœud est à $T_0$ parce que l’eau pure et la glace y **coexistent à l’équilibre à pression fixée**. La chaleur latente libérée varie avec la vitesse de solidification, sans variation de la température de changement d’état. Aucun flux thermique supplémentaire à travers $D$ n’est à introduire.

### Q17
#### Solution

En divisant le bilan de Q15 par $S$, on obtient

$$\boxed{\rho_g l_f\dot z_g=\frac{T_0-T_2}{z_g/\lambda_g+1/h}-\frac{T_1-T_0}{e/\lambda_e}}$$

Sous l’hypothèse $e/\lambda_e\gg z_g/\lambda_g+1/h$, l’apport de l’eau est négligeable devant la puissance évacuée, d’autant que $T_1-T_0<T_0-T_2$. Posons $\Delta T=T_0-T_2$. En multipliant par la résistance surfacique de sortie et en intégrant avec $z_g(0)=0$, on trouve dans ce modèle réduit

$$z_g^2+\frac{2\lambda_g}{h}z_g=\frac{2\lambda_g\Delta T}{\rho_g l_f}\,t.$$

La forme demandée est donc

$$\boxed{\tau_g\left(\ell_g z_g+z_g^2\right)=\ell_g^2 t}$$

avec

$$\begin{aligned}
\ell_g&=\frac{2\lambda_g}{h},\\
\tau_g&=\frac{2\rho_g l_f\lambda_g}{h^2(T_0-T_2)}.
\end{aligned}$$

### Q18
#### Solution

La racine positive ou nulle est

$$\boxed{z_g(t)=\frac{\ell_g}{2}\left(\sqrt{1+\frac{4t}{\tau_g}}-1\right)}$$

La courbe part de l’origine, est croissante et concave. Points de tracé en variables réduites :

| $t/\tau_g$ | $0$ | $3/4$ | $2$ | $6$ |
|---|---:|---:|---:|---:|
| $z_g/\ell_g$ | $0$ | $1/2$ | $1$ | $2$ |

- **Couche mince**, $t\ll\tau_g$ : $z_g\sim h(T_0-T_2)t/(\rho_g l_f)$. La résistance d’interface avec l’air domine ; le flux et la vitesse de croissance sont presque constants.
- **Couche épaisse**, $t\gg\tau_g$ : $z_g\sim\sqrt{2\lambda_g(T_0-T_2)t/(\rho_g l_f)}$. La conduction à travers la glace limite la croissance, désormais en $\sqrt t$.

Ce second régime vaut tant que l’apport thermique de l’océan reste négligeable.

## Partie III — La spirale d’Ekman

### Q19
#### Solution

**L’eau liquide froide est plus visqueuse qu’à température ambiante.** Pour l’eau liquide dans cet intervalle de températures, le réchauffement facilite les réarrangements moléculaires nécessaires au cisaillement et diminue la viscosité dynamique.

### Q20
#### Solution

Ici $T_0$ désigne la durée du jour. Au pôle Nord, $\vec\Omega=(2\pi/T_0)\vec e_z$. Les forces massiques de pesanteur et de Coriolis sont respectivement

$$\begin{aligned}
\vec a_g&=-g_0\vec e_z,\\
\vec a_C&=\frac{4\pi}{T_0}\left(v_y\vec e_x-v_x\vec e_y\right).
\end{aligned}$$

La seconde expression provient de $-2\vec\Omega\times\vec v$. Pour une rotation terrestre uniforme, il n’y a pas de terme d’Euler et **le terme centrifuge est nul sur l’axe polaire**. Il n’y a pas de force d’entraînement supplémentaire à ajouter à la pesanteur dans le modèle local.

### Q21
#### Solution

Dans le référentiel terrestre, l’équation de Navier–Stokes s’écrit ici

$$\rho_e\left[\partial_t\vec v+(\vec v\cdot\nabla)\vec v\right]=-\nabla P+\eta_e\nabla^2\vec v-\rho_e g_0\vec e_z-2\rho_e\vec\Omega\times\vec v.$$

L’accélération locale est nulle par stationnarité et l’accélération convective est nulle car $v_z=0$ et $\vec v$ ne dépend que de $z$. La viscosité et la force de Coriolis n’ont pas de composante verticale. Ainsi $\partial_zP=-\rho_e g_0$. Comme $P(x,y,0)=P_0$ est uniforme, on obtient

$$\boxed{P(z)=P_0-\rho_e g_0 z}$$

### Q22
#### Solution

Posons $f=4\pi/T_0$ et $\nu_e=\eta_e/\rho_e$. Les composantes horizontales de l’équation de Q21 donnent

$$\begin{aligned}
\nu_e v_x''&=-f v_y,\\
\nu_e v_y''&=f v_x.
\end{aligned}$$

On choisit pour $\delta$ la longueur d’atténuation du courant :

$$\boxed{\delta=\sqrt{\frac{2\nu_e}{f}}=\sqrt{\frac{\eta_e T_0}{2\pi\rho_e}}}$$

Avec la viscosité moléculaire donnée, $\delta\simeq0{,}15\ \mathrm m$. Les équations deviennent $v_x''=-2v_y/\delta^2$ et $v_y''=2v_x/\delta^2$.

### Q23
#### Solution

Posons $U=v_x+i v_y$. Le système précédent devient

$$U''=\frac{2i}{\delta^2}U.$$

Ses exposants caractéristiques sont $\pm(1+i)/\delta$. Puisque l’océan occupe $z<0$, seule l’exponentielle d’exposant à partie réelle **positive** décroît en profondeur. Avec $U(0)=v_0$, on a $U(z)=v_0\exp[(1+i)z/\delta]$. Ainsi

$$\boxed{v_x(z)=v_0 e^{z/\delta}\cos(z/\delta)}$$

$$\boxed{v_y(z)=v_0 e^{z/\delta}\sin(z/\delta)}$$

### Q24
#### Solution

À la profondeur $d=-z>0$, la norme est $v_0 e^{-d/\delta}$ et le vecteur a tourné de $d/\delta$ radians **vers la droite** depuis la surface. Pour une déviation à droite $\gamma$ comprise entre $20^\circ$ et $40^\circ$ sur le premier tour, on a donc

$$\frac{\|\vec v\|}{v_0}=e^{-\gamma}\simeq 0{,}50\ \text{à}\ 0{,}71,$$

où l’exponentielle utilise $\gamma$ en radians. Ce rapport est relatif à **l’eau de surface**, non au vent. Si le pack est entraîné à cette profondeur, une dérive à $2\,\%$ de la vitesse $V_{\mathrm{vent}}$ est possible pour

$$\frac{v_0}{V_{\mathrm{vent}}}\simeq0{,}02\,e^\gamma,$$

soit environ $2{,}8\,\%$ à $4{,}0\,\%$. **Le sens de déviation est compatible ; le pourcentage observé n’est pas prédit sans une relation entre vent et eau de surface et une profondeur d’entraînement.** Si l’on assimilait $v_0$ à la vitesse du vent, les deux observations ne seraient pas simultanément reproduites.

## Bilan

L’aiguille à pivot vertical mesure le champ horizontal, non le champ total. Pour le traîneau, l’adhérence fixe le seuil de départ, tandis que le frottement dynamique fixe la traction tangentielle. Pour la banquise, la différence entre puissance évacuée et puissance reçue détermine la vitesse de solidification ; le changement de résistance dominante explique le passage de $t$ à $\sqrt t$. Dans l’océan, l’équilibre entre viscosité et force de Coriolis lie l’atténuation de la vitesse à la rotation de sa direction.
