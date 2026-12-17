# Mines-Ponts PSI — Physique 2 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/7f24cbf02e421a892192a0c1aae6b4d736299fa7#diff-99a2f9d8a0c88d696a9f1d16f1d7f38651de5504125bdae5695b094402e821be) |

## Présentation du sujet

Épreuve de Physique II du concours Mines-Ponts, filière PSI, session 2023 (durée 4 h, calculatrice interdite), intitulée « Planche à voile et vagues ». Deux parties totalement indépendantes, 30 questions au total :

- **Partie I — Étude de la planche à voile** (Q1–Q14) : modèle cinétique de la propulsion par le vent en vent arrière (Q1–Q6), puis navigation « au près » avec portance et traînée de la voile, et résistance de l'eau sur la planche et sa dérive (Q7–Q14) ;
- **Partie II — Physique des vagues** (Q15–Q30) : équations générales du fluide (conservation de la masse, Euler, conditions aux limites), théorie de la vague linéaire (séparation des variables, relation de dispersion, vitesses de phase et de groupe, battements de deux ondes), puis réfraction et amplitude au changement brutal de profondeur (Q28–Q30).

Notions mobilisées : chocs et quantité de mouvement, changement de référentiel (vent apparent), mécanique des fluides parfaits (conservation de la masse, équation d'Euler, relation de Bernoulli, potentiel des vitesses), ondes (dispersion, vitesse de groupe, interférences), conservation de l'énergie. Applications numériques à 2 chiffres significatifs.

## Partie I.A — Navigation par vent arrière

### Q1
#### Solution

Pour les Q1 à Q3, on néglige le déplacement de la voile devant celui de l'air, ce qui revient à traiter la voile comme fixe. La Q5 introduira la vitesse relative.

Les particules d'air, de masse $m$ et de vitesse $\vec{v}_v = v_v\vec{e}_x$, ont pour densité volumique de nombre $n = \rho_a/m$. Pendant un temps $\tau$, toutes les particules contenues dans le cylindre de base $S$ (la voile) et de longueur $v_v\tau$ côté amont heurtent la voile :

$$\boxed{N = \frac{\rho_a\,S\,v_v\,\tau}{m}}$$

### Q2
#### Solution

Hypothèses : la collision dure le temps $\tau$ ; la particule cède intégralement sa quantité de mouvement à la voile (choc parfaitement mou) ; on néglige la pesanteur et toute autre action pendant le choc. La particule arrive avec la quantité de mouvement $m v_v\vec{e}_x$ et s'arrête au contact de la voile, donc l'impulsion cédée à la voile vaut $m v_v\vec{e}_x$. La force moyenne associée à l'impact d'une particule est :

$$\boxed{\vec{f} = \frac{m v_v}{\tau}\,\vec{e}_x}$$

### Q3
#### Solution

La force propulsive totale est la somme des $N$ forces élémentaires, $\vec{F} = N\vec{f}$ :

$$\vec{F} = \frac{\rho_a S v_v \tau}{m}\times\frac{m v_v}{\tau}\vec{e}_x$$

$$\boxed{\vec{F} = \rho_a S v_v^2\,\vec{e}_x}$$

### Q4
#### Solution

La voile est un triangle isocèle dont les deux côtés de longueur $a$ font entre eux l'angle au sommet $\alpha$ :

$$\boxed{S = \frac{1}{2}a^2\sin\alpha}$$

**Surface $S'$ (vue de face).** Sur la figure 1, le mât $OA$ est incliné vers la droite. On note $B$ le troisième sommet et $C$ l'intersection de $AB$ avec la verticale passant par $O$.

Le segment $AC$ fait l'angle $\alpha+\theta$ avec la verticale descendante. En projetant sur l'axe horizontal dirigé vers la droite, on obtient $AC\sin(\alpha+\theta)=a\sin\theta$.

Le triangle grisé $OAC$ et la voile $OAB$ ont la même hauteur issue de $O$. Le rapport de leurs aires vaut donc $AC/AB$, avec $AB=a$.

$$\boxed{S' = S\,\frac{AC}{AB} = \frac{1}{2}a^2\sin\alpha\,\frac{\sin\theta}{\sin(\alpha+\theta)}}$$

**Configuration $\mathcal{S}$.** Sous une pression uniforme, la force se répartit au prorata des aires. La répartition symétrique impose donc $S'=S/2$, soit $AC=AB/2$. On en déduit

$$\sin(\alpha+\theta_d) = 2\sin\theta_d$$

En développant $\sin(\alpha+\theta_d) = \sin\alpha\cos\theta_d+\cos\alpha\sin\theta_d$ :

$$\boxed{\tan\theta_d = \frac{\sin\alpha}{2-\cos\alpha}}$$

Pour $\alpha = 60^\circ$ :

$$\tan\theta_d = \frac{\sqrt{3}/2}{3/2} = \frac{1}{\sqrt{3}}$$

$$\boxed{\theta_d = 30^\circ}$$

### Q5
#### Solution

Dans le référentiel entraîné avec la planche (translation à la vitesse $\vec{v}_p$), la vitesse du vent, dite vent apparent, est :

$$\boxed{\vec{v}_{va} = \vec{v}_v-\vec{v}_p = (v_v-v_p)\,\vec{e}_x}$$

La norme du vent apparent est $v_{va}=|v_v-v_p|$. La force de la relation (1) est dirigée dans le sens de ce vent quand il est non nul.

### Q6
#### Solution

En mouvement uniforme, la résultante des forces horizontales est nulle, soit $\vec{F}_{pro}+\vec{F}_{res} = \vec{0}$. Si $v_p\ge v_v$, la force du vent est nulle ou dirigée vers l'arrière et ne peut équilibrer la résistance de l'eau. On a donc $v_p<v_v$.

Les relations (1) et (2) donnent

$$\frac{1}{2}\rho_a C_v S (v_v-v_p)^2 = \frac{1}{2}\rho_e C_p S_p v_p^2$$

Avec $\sigma = \sqrt{\rho_e C_p S_p/(\rho_a C_v S)}>0$, on obtient $\sigma^2 v_p^2=(v_v-v_p)^2$. La racine positive donne $\sigma v_p=v_v-v_p$.

$$\boxed{v_p = \frac{v_v}{1+\sigma} = \frac{v_v}{1+\sqrt{\dfrac{\rho_e C_p S_p}{\rho_a C_v S}}}}$$

Puisque $\sigma>0$, on a $v_p < v_v$ : **dans ce modèle de vent arrière, la planche ne peut pas aller plus vite que le vent.**

## Partie I.B — Navigation « au près »

On note $\beta_0\in(0,\pi/2)$ l'angle aigu entre $\vec{v}_p$ et la direction opposée au vent, de sorte que $\vec{v}_v\cdot\vec{v}_p = -v_v v_p\cos\beta_0 < 0$ et $v_{va}^2 = v_v^2+v_p^2+2v_v v_p\cos\beta_0$.

### Q7
#### Solution

Le vent apparent est $\vec{v}_{va} = \vec{v}_v-\vec{v}_p$, donc :

$$v_{va}^2 = v_v^2+v_p^2-2\vec{v}_v\cdot\vec{v}_p = v_v^2+v_p^2+2v_v v_p\cos\beta_0$$

Comme $0<\beta_0<\pi/2$, on a $\cos\beta_0>0$, d'où $v_{va}^2 > v_v^2$ :

$$\boxed{v_{va} > v_v}$$

### Q8
#### Solution

La vitesse de la planche étant constante en module et direction, son accélération est nulle ; le principe fondamental de la dynamique donne $\vec{F}_{pro}+\vec{F}_{res} = \vec{0}$, donc les deux forces sont opposées et de même intensité :

$$\boxed{\|\vec{F}_{res}\| = \|\vec{F}_{pro}\|}$$

Sur la figure 3, on reporte $\vec{v}_{va}=\overrightarrow{AB}$, puis $\vec{v}_p=\overrightarrow{BC}$ vers le haut et la droite, parallèlement à la trajectoire. Le vent réel est $\vec{v}_v=\overrightarrow{AC}=\vec{v}_{va}+\vec{v}_p$. On choisit ici la longueur de $BC$ pour que le vent réel soit vertical sur la page, comme sur la figure 2.

```text
   Vitesses (vue de dessus)          Forces (vue de dessus)

                   A                 F_res
                  /|                    ↖
                 / |                      \
           v_va /  | v_v                    •  eau
               /   ↓
              /    C                 C_E •     voile
             /   ↗                         \
            /  / v_p                         ↘
           ↙ /                                F_pro
          B
```

Dans le plan horizontal de l'eau, on trace $\vec{F}_{res}$ vers le haut et la gauche, de même longueur que $\vec{F}_{pro}$ dans le plan horizontal de la voile.

### Q9
#### Solution

Sur la figure 3, $\vec{F}_{pro}$ est oblique à la trajectoire. Sa composante latérale doit donc être compensée par celle de la force de l'eau.

$$\vec{F}_{\perp} = \frac{1}{2}\rho_e C_{p,\perp}(\beta_e)S_p v_p^2\,\vec{e}_{\perp,p}$$

Or $C_{p,\perp}(0)=0$. Si l'angle $\beta_e$ entre l'axe de la planche et sa vitesse était nul, la résistance de l'eau serait purement longitudinale. **Il faut donc $\beta_e\neq 0$** pour que la dérive fournisse l'appui latéral.

### Q10
#### Solution

Les composantes $\vec{F}_{\parallel}$ et $\vec{F}_{\perp}$ de la résistance sont orthogonales, de même que $\vec{F}_{por}$ et $\vec{F}_{tra}$ :

$$\|\vec{F}_{res}\|^2 = \left(\frac{1}{2}\rho_e S_p v_p^2\right)^2\left(C_{p,\parallel}^2+C_{p,\perp}^2\right)$$

$$\|\vec{F}_{pro}\|^2 = \left(\frac{1}{2}\rho_a S v_{va}^2\right)^2\left(C_{v,\perp}^2+C_{v,\parallel}^2\right)$$

En prenant les racines positives et en égalant les normes (Q8), on obtient $v_{va}^2 = \sigma_1 v_p^2$ avec

$$\boxed{\sigma_1 = \frac{\rho_e S_p}{\rho_a S}\sqrt{\frac{C_{p,\parallel}(\beta_e)^2+C_{p,\perp}(\beta_e)^2}{C_{v,\parallel}(\beta)^2+C_{v,\perp}(\beta)^2}}}$$

Comme $v_{va}^2 = v_p^2+v_v^2+2v_p v_v\cos\beta_0$, on retrouve la relation (5) :

$$\boxed{v_p^2+v_v^2+2v_p v_v\cos\beta_0 = \sigma_1 v_p^2}$$

### Q11
#### Solution

D'après la relation (5) :

$$\sigma_1 = \frac{v_p^2+v_v^2+2v_p v_v\cos\beta_0}{v_p^2} = 1+\left(\frac{v_v}{v_p}\right)^2+2\frac{v_v}{v_p}\cos\beta_0$$

Si $0<\beta_0<\pi/2$, alors $\cos\beta_0>0$ et les deux termes ajoutés à 1 sont strictement positifs :

$$\boxed{\sigma_1 > 1}$$

### Q12
#### Solution

Posons $u = v_p/v_v$ et $c = \cos\beta_0$. La relation (5) s'écrit $(\sigma_1-1)u^2-2cu-1 = 0$, dont la racine positive est :

$$u = \frac{c+\sqrt{c^2+\sigma_1-1}}{\sigma_1-1}$$

Le polynôme $P(X)=(\sigma_1-1)X^2-2cX-1$ a deux racines de signes opposés, puisque leur produit vaut $-1/(\sigma_1-1)<0$. Il est négatif entre elles. Ainsi $u>1$ équivaut à $P(1)=\sigma_1-2-2c<0$.

$$\boxed{v_p > v_v \iff \cos\beta_0 > \frac{\sigma_1-2}{2}}$$

### Q13
#### Solution

D'après Q12, $v_p = v_v\dfrac{\cos\beta_0+\sqrt{\cos^2\beta_0+\sigma_1-1}}{\sigma_1-1}$. À $\sigma_1$ fixé, cette fonction est croissante en $\cos\beta_0$, car :

$$\frac{d}{dc}\left[\frac{c+\sqrt{c^2+\sigma_1-1}}{\sigma_1-1}\right] = \frac{1}{\sigma_1-1}\left[1+\frac{c}{\sqrt{c^2+\sigma_1-1}}\right] > 0$$

Il faut donc choisir $\beta_0$ aussi petit que possible. Comme $0<\beta_0<\pi/2$, la borne supérieure n'est pas atteinte.

$$\boxed{\lim_{\beta_0\to0^+}v_p = \frac{v_v(1+\sqrt{\sigma_1})}{\sigma_1-1} = \frac{v_v}{\sqrt{\sigma_1}-1}}$$

### Q14
#### Solution

À $\beta_0$ fixé, posons $a = \sigma_1-1>0$ et $c=\cos\beta_0$. Le rapport $v_p/v_v = \dfrac{c+\sqrt{c^2+a}}{a}$ a pour dérivée par rapport à $a$ :

$$\frac{d}{da}\left[\frac{c+\sqrt{c^2+a}}{a}\right] = -\frac{1}{a^2}\left[\frac{\sqrt{c^2+a}}{2}+c+\frac{c^2}{2\sqrt{c^2+a}}\right] < 0$$

La vitesse décroît donc avec $\sigma_1$. **Il faut minimiser $\sigma_1$ parmi les réglages compatibles avec l'équilibre des forces.** D'après Q10, le rapport à minimiser fait intervenir les deux composantes de chaque force.

Si l'on impose seulement $\sigma_1>1$, le modèle n'admet aucun maximum fini puisque $v_p\to+\infty$ lorsque $\sigma_1\to1^+$.

## Partie II.A — Les équations de la vague linéaire

### Q15
#### Solution

Dans le volume fixe $d\tau=dx\,dy\,dz$, la masse nette reçue par les faces normales à l'axe $x$ pendant $dt$ vaut, au premier ordre en $dx$,

$$\begin{aligned}\delta m_x &= \big[(\rho u_x)(x,z,t)-(\rho u_x)(x+dx,z,t)\big]\,dy\,dz\,dt\\ &\simeq -\frac{\partial(\rho u_x)}{\partial x}\,d\tau\,dt.\end{aligned}$$

On procède de même selon $z$. Comme $u_y=0$, la variation de masse dans le volume est $\delta m_x+\delta m_z$. On obtient ainsi

$$\frac{\partial\rho}{\partial t}\,d\tau\,dt = -\left[\frac{\partial(\rho u_x)}{\partial x}+\frac{\partial(\rho u_z)}{\partial z}\right]d\tau\,dt$$

$$\boxed{\frac{\partial\rho}{\partial t}+\frac{\partial(\rho u_x)}{\partial x}+\frac{\partial(\rho u_z)}{\partial z} = 0}$$

### Q16
#### Solution

En développant les dérivées de Q15, on obtient

$$\underbrace{\frac{\partial\rho}{\partial t}+u_x\frac{\partial\rho}{\partial x}+u_z\frac{\partial\rho}{\partial z}}_{D\rho/Dt}+\rho\,\vec{\nabla}\cdot\vec{u}=0.$$

L'incompressibilité signifie que chaque particule conserve sa masse volumique, donc $D\rho/Dt=0$. Comme $\rho>0$,

$$\boxed{\vec{\nabla}\cdot\vec{u}=\frac{\partial u_x}{\partial x}+\frac{\partial u_z}{\partial z}=0}$$

### Q17
#### Solution

Avec $\vec{u} = \vec{\nabla}\varphi$, la condition $\vec{\nabla}\cdot\vec{u}=0$ s'écrit :

$$\boxed{\Delta\varphi = \frac{\partial^2\varphi}{\partial x^2}+\frac{\partial^2\varphi}{\partial z^2} = 0}$$

(équation de Laplace).

### Q18
#### Solution

L'axe $z$ étant orienté vers le haut, on prend $\vec{g}=-g\vec{e}_z$ avec $g>0$, comme dans (6). Le signe moins manque dans la phrase qui précède cette équation.

$$\rho\frac{\partial\vec{u}}{\partial t}+\rho\vec{\nabla}\frac{u^2}{2} = -\rho g\vec{e}_z-\vec{\nabla}p$$

On suppose en outre le fluide homogène, de sorte que $\rho$ est uniforme et $\vec{\nabla}p/\rho = \vec{\nabla}(p/\rho)$. Comme $\vec{u}=\vec{\nabla}\varphi$, on a $\partial_t\vec{u}=\vec{\nabla}(\partial_t\varphi)$. Après division par $\rho$, l'équation devient

$$\vec{\nabla}\left(\frac{\partial\varphi}{\partial t}+\frac{u^2}{2}+gz+\frac{p}{\rho}\right) = \vec{0}$$

À chaque instant, la quantité entre parenthèses est donc constante dans tout le domaine fluide connexe. Cette constante peut dépendre du temps.

$$\boxed{\frac{\partial\varphi}{\partial t}+\frac{u^2}{2}+gz+\frac{p}{\rho} = f(t)}$$

En régime stationnaire, on peut choisir un potentiel indépendant du temps car $\partial_t\vec{u}=\vec{0}$. On retrouve le **théorème de Bernoulli** dans tout le fluide.

$$p+\frac{1}{2}\rho u^2+\rho g z = \text{constante}$$

### Q19
#### Solution

Un point matériel de la surface libre $z=\eta(x,t)$ y reste : $\frac{D}{Dt}(z-\eta)=0$, soit $u_z-\frac{\partial\eta}{\partial t}-u_x\frac{\partial\eta}{\partial x}=0$ en $z=\eta$.

Avec $\vec{u}=\vec{\nabla}\varphi$, on retrouve en $z=\eta(x,t)$ la condition (8).

$$\boxed{\frac{\partial\varphi}{\partial z}=\frac{\partial\eta}{\partial t}+\frac{\partial\varphi}{\partial x}\frac{\partial\eta}{\partial x}}$$

### Q20
#### Solution

À la surface libre, la pression vaut la pression atmosphérique (on néglige la tension superficielle) :

$$\boxed{p(x,z=\eta,t) = p_0}$$

En reportant dans l'équation de Q18 avec $f(t)=f_0 = p_0/\rho$ :

$$\frac{\partial\varphi}{\partial t}+\frac{u^2}{2}+g\eta+\frac{p_0}{\rho} = \frac{p_0}{\rho}$$

On en déduit la seconde condition de surface libre.

$$\boxed{\eta = -\frac{1}{g}\left(\frac{\partial\varphi}{\partial t}+\frac{u^2}{2}\right)_{z=\eta}}$$

### Q21
#### Solution

Pour une solution non identiquement nulle $\varphi=X(x,t)Z(z)$, l'équation de Laplace donne

$$Z\,\frac{\partial^2 X}{\partial x^2}+X\,Z''=0.$$

Là où $XZ\neq 0$, on a $-\dfrac{\partial^2 X/\partial x^2}{X}=\dfrac{Z''}{Z}$. Le premier membre ne dépend que de $x,t$ et le second que de $z$. Leur valeur commune est donc une constante $\mu$.

En fixant dans l'équation initiale un $z$ tel que $Z(z)\ne0$, puis un couple $(x,t)$ tel que $X(x,t)\ne0$, on obtient les deux équations partout, y compris aux zéros des facteurs.

$$\boxed{\begin{aligned}\frac{\partial^2 X}{\partial x^2}&=-\mu X\\ Z''&=\mu Z\end{aligned}}$$

Le sujet admet $\mu>0$. On pose alors $\mu=k^2$ avec $k>0$.

### Q22
#### Solution

La condition cinématique (8) linéarisée en $z=0$ est $\frac{\partial\varphi}{\partial z}\big|_{z=0} = \frac{\partial\eta}{\partial t}$. Avec $\eta = A\cos(kx-\omega t)$ et $\varphi = XZ$ :

$$X\,Z'(0) = A\omega\sin(kx-\omega t)$$

ce qui est réalisé en prenant :

$$\boxed{\begin{aligned}X(x,t)&=\sin(kx-\omega t)\\ \gamma=Z'(0)&=A\omega\end{aligned}}$$

### Q23
#### Solution

La solution générale de $Z''=k^2Z$ s'écrit $Z(z)=C\cosh[k(z+H)]+D\sinh[k(z+H)]$. Au fond, $Z'(-H)=kD=0$ impose $D=0$. La condition de Q22 donne alors $kC\sinh(kH)=A\omega$, d'où

$$\boxed{\begin{aligned}Z(z)&=\zeta\,\frac{\cosh[k(z+H)]}{\sinh(kH)}\\ \zeta&=\frac{A\omega}{k}\end{aligned}}$$

La solution $\varphi(x,z,t) = X(x,t)Z(z)$ est la « vague linéaire ».

### Q24
#### Solution

La condition dynamique linéarisée en $z=0$ est $g\eta = -\frac{\partial\varphi}{\partial t}\big|_{z=0}$. Avec $\eta = A\cos(kx-\omega t)$ et $\varphi(x,0,t) = \sin(kx-\omega t)Z(0)$ :

$$gA\cos(kx-\omega t) = \omega Z(0)\cos(kx-\omega t)$$

$$gA = \omega\,\zeta\coth(kH) = \omega\,\frac{A\omega}{k}\coth(kH)$$

$$\boxed{\omega^2 = gk\tanh(kH)}$$

### Q25
#### Solution

La vitesse de phase est $v_\varphi = \omega/k$ :

$$\boxed{v_\varphi = \sqrt{\frac{g}{k}\tanh(kH)}}$$

- **Eau peu profonde** ($kH\ll1$, $\tanh(kH)\simeq kH$) :

$$v_\varphi \simeq \sqrt{gH}$$

indépendante de la longueur d'onde : le milieu est non dispersif.

- **Eau profonde** ($kH\gg1$, $\tanh(kH)\simeq 1$) :

$$v_\varphi \simeq \sqrt{\frac{g}{k}} = \sqrt{\frac{g\lambda}{2\pi}}$$

qui croît avec la longueur d'onde : le milieu est dispersif.

### Q26
#### Solution

La vitesse de groupe est $v_g = \frac{d\omega}{dk}$. En dérivant $\omega^2 = gk\tanh(kH)$ :

$$2\omega\frac{d\omega}{dk} = g\tanh(kH)+\frac{gkH}{\cosh^2(kH)}$$

En utilisant $g\tanh(kH) = \omega^2/k$ et $v_\varphi = \omega/k$ :

$$v_g = \frac{v_\varphi}{2}\left[1+\frac{kH}{\sinh(kH)\cosh(kH)}\right]$$

Avec $\sinh(2s)=2\sinh s\cosh s$, on reconnaît la forme demandée pour **$n=2$**.

$$\boxed{v_g = \frac{v_\varphi}{2}\left[1+\frac{2kH}{\sinh(2kH)}\right]}$$

Pour $s>0$, $\sinh s>s$ car $\cosh s>1$ et $\sinh 0=0$. Ainsi $0<2kH/\sinh(2kH)<1$ et

$$\boxed{\frac12<\frac{v_g}{v_\varphi}<1}$$

Ces deux bornes sont des valeurs limites.

$$kH\to 0 :\ \frac{2kH}{\sinh(2kH)}\to 1 \ \Rightarrow\ \boxed{\frac{v_g}{v_\varphi}\to 1}$$

$$kH\to\infty :\ \frac{2kH}{\sinh(2kH)}\to 0 \ \Rightarrow\ \boxed{\frac{v_g}{v_\varphi}\to \frac{1}{2}}$$

### Q27
#### Solution

Par superposition, $\eta = \eta_1+\eta_2 = A\cos(k_1x-\omega_1t)+A\cos(k_2x-\omega_2t)$. Avec $\cos a+\cos b = 2\cos\frac{a+b}{2}\cos\frac{a-b}{2}$ :

$$\eta = 2A\cos\left(\frac{k_1+k_2}{2}x-\frac{\omega_1+\omega_2}{2}t\right)\cos\left(\frac{k_1-k_2}{2}x-\frac{\omega_1-\omega_2}{2}t\right)$$

Quitte à échanger les indices, on suppose $0<k_1<k_2$. D'après Q26, $d\omega/dk>0$, donc $\omega_1<\omega_2$. Par parité du cosinus,

$$\boxed{\eta(x,t) = 2A\cos(kx-\omega t)\cos(k'x-\omega't)}$$

avec

$$\begin{aligned}k&=\frac{k_2-k_1}{2}, & k'&=\frac{k_1+k_2}{2},\\ \omega&=\frac{\omega_2-\omega_1}{2}, & \omega'&=\frac{\omega_1+\omega_2}{2}.\end{aligned}$$

On a bien $k<k'$ et $\omega<\omega'$. La **porteuse** de longueur d'onde $\lambda'=2\pi/k'$ est modulée par le facteur $2A\cos(kx-\omega t)$, de période spatiale $\lambda=2\pi/k$.

Par exemple, à $t=0$ avec $k'=4k$, le profil est $\eta(x,0)=2A\cos(kx)\cos(4kx)$. Les pointillés indiquent les deux courbes $\pm 2A\cos(kx)$. Les flèches partent de $x=0$.

```text
    η
 2A |*...                       .......                       ...*
    | \  ...                 ...       ...                 ...  /
    |  \    ...           ./*\           /*\.           ...    /
    |  \       .         ./   \         /   \.         .       /
    |   \       ..     ../    \         /    \..     ..       /
    |   \        /*\ ..  /     \       /     \  .. /*\        /
  0 |----\------/---\---/------\-------/------\---/---\------/-------> x
    |    \     /  .. \*/        \     /        \*/ ..  \     /
    |     \    /..     ..       \     /       ..     ..\    /
    |     \   /.         .       \   /       .         .\   /
    |      \*/.           ...    \   /    ...           .\*/
    |    ...                 ...  \ /  ...                 ...
-2A |....                       ...*...                       ....
     <----- λ′ ----->
     <---------------------------- λ ---------------------------->
```

## Partie II.B — De l'influence du fond

### Q28
#### Solution

Les pointillés de la figure 4 sont des **fronts d'onde**. À un instant fixé, la phase est constante sur chaque droite perpendiculaire à $\vec{k}$. Les crêtes correspondent à une phase nulle modulo $2\pi$.

Dans la définition de la position horizontale, on lit $\vec{R}=x\vec{e}_x+y\vec{e}_y$ conformément aux axes de la figure 4. La continuité du profil à l'interface $x=0$ impose pour tout $y$ et tout $t$

$$A_1\cos(k_1 y\sin i_1-\omega t) = A_2\cos(k_2 y\sin i_2-\omega t).$$

En $y=t=0$, on obtient $\boxed{A_1=A_2}$. En dérivant ensuite par rapport à $y$ en $y=0$ à l'instant $\omega t=\pi/2$, on trouve pour une amplitude non nulle

$$\boxed{k_1\sin i_1 = k_2\sin i_2}.$$

En eau peu profonde, la pulsation commune donne $k_j\simeq\omega/\sqrt{gH_j}$ pour $j=1,2$. En incidence oblique, on en déduit

$$\boxed{\frac{\sin i_1}{\sin i_2} = \frac{k_2}{k_1} \simeq \sqrt{\frac{H_1}{H_2}}}$$

Ainsi, dans l'approximation du sujet, $\boxed{f(x)=\sqrt{x}}$. En incidence normale, la relation sans quotient donne directement $i_2=i_1=0$.

(C'est la loi de Snell-Descartes $\sin i/v_\varphi = \text{constante}$, avec $v_\varphi=\sqrt{gH}$ en eau peu profonde.)

### Q29
#### Solution

À l'approche du rivage, la profondeur $H$ diminue, donc $k$ augmente. Pour une incidence initialement oblique et $H_2<H_1$, on a en eau peu profonde

$$\sin i_2 = \sin i_1\sqrt{\frac{H_2}{H_1}} < \sin i_1$$

**L'angle $i_2$ diminue : le vecteur d'onde se rapproche de la normale au rivage (l'axe $x$).** Pour une variation continue de la profondeur, la direction de propagation tourne continûment vers la normale à la côte : les vagues abordent le rivage avec leurs crêtes de plus en plus parallèles à la côte.

### Q30
#### Solution

La propagation se fait selon $x$, donc à incidence normale. En régime établi, sans dissipation ni réflexion, le flux moyen $E_m v_g$ par unité de largeur se conserve.

$$\frac{1}{2}\rho g A_1^2\,v_{g1} = \frac{1}{2}\rho g A_2^2\,v_{g2}$$

$$\boxed{\frac{A_2}{A_1} = \sqrt{\frac{v_{g1}}{v_{g2}}}}$$

En eau peu profonde, $v_g\simeq\sqrt{gH}$. Quand $H_2<H_1$, la vague ralentit et **son amplitude augmente** pour transporter la même puissance par unité de largeur.

$$\boxed{\frac{A_2}{A_1}\simeq\left(\frac{H_1}{H_2}\right)^{1/4}>1}$$

**Ce résultat contredit l'égalité $A_1=A_2$ de Q28** dès que les vitesses de groupe diffèrent. Sur une marche de profondeur, il faut tenir compte d'une onde réfléchie. La continuité porte alors sur la somme des ondes incidente et réfléchie du côté 1 et sur l'onde transmise du côté 2.

La loi $A\propto H^{-1/4}$ s'applique à une profondeur variant progressivement, lorsque la réflexion est négligeable et que les hypothèses de la théorie linéaire restent valables.

## Bilan

- **Partie I (planche à voile)**. Le modèle cinétique donne $N=\rho_a S v_v\tau/m$ et $\vec{F}=\rho_a S v_v^2\vec{e}_x$ pour une voile fixe. En vent arrière, $v_p = v_v/(1+\sigma) < v_v$.
- **Au près**, $v_{va}^2 = v_v^2+v_p^2+2v_v v_p\cos\beta_0$. L'égalité des normes donne $\sigma_1 = (\rho_e S_p/(\rho_a S))\sqrt{(C_{p,\parallel}^2+C_{p,\perp}^2)/(C_{v,\parallel}^2+C_{v,\perp}^2)} > 1$. On a $v_p>v_v \iff \cos\beta_0 > (\sigma_1-2)/2$. À l'autre paramètre fixé, la vitesse augmente quand $\beta_0$ ou $\sigma_1$ diminue.
- **Vague linéaire**. La conservation de la masse s'écrit $\partial_t\rho+\vec{\nabla}\cdot(\rho\vec{u})=0$. En écoulement incompressible et irrotationnel, $\vec{\nabla}\cdot\vec{u}=0$ et $\Delta\varphi=0$. Les conditions linéarisées en $z=0$ sont $\partial_z\varphi=\partial_t\eta$ et $g\eta=-\partial_t\varphi$.
- **Dispersion**. Avec $Z(z)\propto\cosh[k(z+H)]$, on obtient $\omega^2 = gk\tanh(kH)$ et $v_\varphi=\sqrt{g\tanh(kH)/k}$, soit $\sqrt{gH}$ en eau peu profonde et $\sqrt{g/k}$ en eau profonde.
- **Vitesse de groupe et battements**. On a $v_g=(v_\varphi/2)[1+2kH/\sinh(2kH)]$, donc $1/2<v_g/v_\varphi<1$ pour $kH>0$. Les nombres d'onde de la porteuse et de la modulation sont respectivement $k'=(k_1+k_2)/2$ et $k=|k_1-k_2|/2$.
- **Influence du fond**. En eau peu profonde, la loi de Snell $\sin i_1/\sin i_2=\sqrt{H_1/H_2}$ décrit la réfraction vers la normale au rivage en incidence oblique. En incidence normale sans réflexion ni dissipation, $A_2/A_1=\sqrt{v_{g1}/v_{g2}}$. La loi $A\propto H^{-1/4}$ décrit alors la croissance de l'amplitude sur un fond de profondeur lentement variable. Une marche impose de tenir compte de la réflexion.
