# Mines-Ponts PSI — Physique 2 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Physique II du concours Mines-Ponts, filière PSI, session 2023 (durée 4 h, calculatrice interdite), intitulée « Planche à voile et vagues ». Deux parties totalement indépendantes, 30 questions au total :

- **Partie I — Étude de la planche à voile** (Q1–Q14) : modèle cinétique de la propulsion par le vent en vent arrière (Q1–Q6), puis navigation « au près » avec portance et traînée de la voile, et résistance de l'eau sur la planche et sa dérive (Q7–Q14) ;
- **Partie II — Physique des vagues** (Q15–Q30) : équations générales du fluide (conservation de la masse, Euler, conditions aux limites), théorie de la vague linéaire (séparation des variables, relation de dispersion, vitesses de phase et de groupe, battements de deux ondes), puis réfraction et amplitude au changement brutal de profondeur (Q28–Q30).

Notions mobilisées : chocs et quantité de mouvement, changement de référentiel (vent apparent), mécanique des fluides parfaits (conservation de la masse, équation d'Euler, relation de Bernoulli, potentiel des vitesses), ondes (dispersion, vitesse de groupe, interférences), conservation de l'énergie. Applications numériques à 2 chiffres significatifs.

**Limite de la source** : dans l'extraction texte, les figures 1 à 4 sont des images non lisibles. Pour les questions qui s'y appuient (géométrie de la voile en Q4, schéma à compléter de la figure 3 en Q8, profil des battements en Q27), la méthode est donnée et le résultat déductible du texte est indiqué ; la limite est signalée dans la revue.

## Partie I.A — Navigation par vent arrière

### Q1
#### Solution

Les particules d'air, de masse $m$ et de vitesse $\vec{v}_v = v_v\vec{e}_x$, ont pour densité volumique de nombre $n = 
ho_a/m$. Pendant un temps $\tau$, toutes les particules contenues dans le cylindre de base $S$ (la voile) et de longueur $v_v\tau$ côté amont heurtent la voile :

$$\boxed{N = \frac{\rho_a\,S\,v_v\,\tau}{m}}$$

### Q2
#### Solution

Hypothèses : la collision dure le temps $\tau$ ; la particule cède intégralement sa quantité de mouvement à la voile (choc parfaitement mou) ; on néglige la pesanteur et toute autre action pendant le choc. La particule arrive avec la quantité de mouvement $m v_v\vec{e}_x$ et repart avec une quantité de mouvement nulle, donc l'impulsion cédée à la voile vaut $m v_v\vec{e}_x$. La force moyenne associée à l'impact d'une particule est :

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

**Surface $S_0$ (vue de face).** Dans le repère $(O,\vec{e}_y,\vec{e}_z)$ de la vue de face, le mât $OA$ fait l'angle $\theta$ avec la verticale. En plaçant le mât incliné vers la gauche et la voile à droite du mât, les sommets du triangle s'écrivent $A = a(-\sin\theta\,\vec{e}_y+\cos\theta\,\vec{e}_z)$ et $B = a\big[(\sin(\alpha+\theta)-\sin\theta)\vec{e}_y+(\cos\theta-\cos(\alpha+\theta))\vec{e}_z\big]$. La verticale $(O,\vec{e}_z)$ coupe le côté $AB$ en $C$ ; la partie grisée, à droite de la verticale, est le triangle $OCB$. Comme $OCB$ et $OAB$ ont leurs bases $CB$ et $AB$ sur la même droite et le même sommet $O$ :

$$S_0 = S\,\frac{CB}{AB}$$

Le point $C$ est donné par $y_C = 0$, soit $AC/AB = \sin\theta/\sin(\alpha+\theta)$, d'où :

$$\boxed{S_0 = \frac{1}{2}a^2\sin\alpha\;\frac{\sin(\alpha+\theta)-\sin\theta}{\sin(\alpha+\theta)}}$$

**Configuration $\mathcal{S}$.** La pression du vent étant uniforme sur la voile, la force se répartit au prorata des aires : la répartition symétrique sur les deux parties séparées par $(O,\vec{e}_z)$ signifie $S_0 = S/2$, soit $C$ au milieu de $AB$, c'est-à-dire $y_A+y_B = 0$ :

$$\sin(\alpha+\theta_d) = 2\sin\theta_d$$

En développant $\sin(\alpha+\theta_d) = \sin\alpha\cos\theta_d+\cos\alpha\sin\theta_d$ :

$$\boxed{\tan\theta_d = \frac{\sin\alpha}{2-\cos\alpha}}$$

Pour $\alpha = 60°$ :

$$\tan\theta_d = \frac{\sin 60°}{2-\cos 60°} = \frac{\sqrt{3}/2}{3/2} = \frac{1}{\sqrt{3}}$$

$$\boxed{\theta_d = 30°}$$

### Q5
#### Solution

Dans le référentiel entraîné avec la planche (translation à la vitesse $\vec{v}_p$), la vitesse du vent, dite vent apparent, est :

$$\boxed{\vec{v}_{va} = \vec{v}_v-\vec{v}_p = (v_v-v_p)\,\vec{e}_x}$$

C'est $v_{va} = v_v-v_p$ qu'il faut prendre en compte dans la relation (1).

### Q6
#### Solution

En mouvement uniforme, la résultante des forces horizontales est nulle : $\vec{F}_{pro}+\vec{F}_{res} = \vec{0}$. Avec la relation (1) appliquée au vent apparent et la relation (2) (on cherche une solution avec $v_p < v_v$) :

$$\frac{1}{2}\rho_a C_v S (v_v-v_p)^2 = \frac{1}{2}\rho_e C_p S_p v_p^2$$

En posant $K = \dfrac{\rho_e C_p S_p}{\rho_a C_v S}$ :

$$K v_p^2 = (v_v-v_p)^2$$

Les vitesses étant positives et $v_p < v_v$, on prend la racine positive $v_p\sqrt{K} = v_v-v_p$, d'où :

$$\boxed{v_p = \frac{v_v}{1+\sqrt{K}} = \frac{v_v}{1+\sqrt{\dfrac{\rho_e C_p S_p}{\rho_a C_v S}}}}$$

Puisque $\sqrt{K}>0$, on a $v_p < v_v$ : **dans ce modèle de vent arrière, la planche ne peut pas aller plus vite que le vent.**

## Partie I.B — Navigation « au près »

On note $\theta\in(0,\pi/2)$ l'angle aigu entre la direction de la planche et la direction opposée au vent, de sorte que $\vec{v}_v\cdot\vec{v}_p = -v_v v_p\cos\theta < 0$ et $v_{va}^2 = v_v^2+v_p^2+2v_v v_p\cos\theta$.

### Q7
#### Solution

Le vent apparent est $\vec{v}_{va} = \vec{v}_v-\vec{v}_p$, donc :

$$v_{va}^2 = v_v^2+v_p^2-2\vec{v}_v\cdot\vec{v}_p = v_v^2+v_p^2+2v_v v_p\cos\theta$$

Comme $0<\theta<\pi/2$, on a $\cos\theta>0$, d'où $v_{va}^2 > v_v^2$ :

$$\boxed{v_{va} > v_v}$$

### Q8
#### Solution

La vitesse de la planche étant constante en module et direction, son accélération est nulle ; le principe fondamental de la dynamique donne $\vec{F}_{pro}+\vec{F}_{res} = \vec{0}$, donc les deux forces sont opposées et de même intensité :

$$\boxed{\|\vec{F}_{res}\| = \|\vec{F}_{pro}\|}$$

Sur la figure 3 (image non lisible dans l'extraction), on complète en traçant $\vec{v}_p$ (norme choisie arbitraire), $\vec{v}_v$ tel que $\vec{v}_{va}=\vec{v}_v-\vec{v}_p$, et $\vec{F}_{res} = -\vec{F}_{pro}$ dans le plan horizontal.

### Q9
#### Solution

En déplacement uniforme, $\vec{F}_{res} = -\vec{F}_{pro}$ : la composante de la force propulsive perpendiculaire à la direction de déplacement doit être compensée par la composante latérale $\vec{F}_{\perp}$ de la résistance de l'eau. Or $\vec{F}_{\perp} = \frac{1}{2}\rho_e C_{p,\perp}(\varepsilon)S_p v_p^2\,\vec{e}_{\perp,p}$ et $C_{p,\perp}(0)=0$ : si $\varepsilon = 0$, la résistance de l'eau est purement longitudinale (opposée à $\vec{v}_p$) et ne peut pas équilibrer la composante latérale de $\vec{F}_{pro}$. **Un tel déplacement uniforme n'est donc possible que si $\varepsilon\neq 0$** : c'est la dérive, inclinée par rapport à la direction de déplacement, qui fournit l'appui latéral.

### Q10
#### Solution

Les composantes $\vec{F}_k$ et $\vec{F}_{\perp}$ de la résistance sont orthogonales, de même que $\vec{F}_{por}$ et $\vec{F}_{tra}$ :

$$\|\vec{F}_{res}\|^2 = \left(\frac{1}{2}\rho_e S_p v_p^2\right)^2\left(C_{p,k}^2+C_{p,\perp}^2\right)$$

$$\|\vec{F}_{pro}\|^2 = \left(\frac{1}{2}\rho_a S v_{va}^2\right)^2\left(C_{por}^2+C_{tra}^2\right)$$

L'égalité des normes (Q8) donne $v_{va}^2 = \lambda_1 v_p^2$ avec :

$$\boxed{\lambda_1 = \left(\frac{\rho_e S_p}{\rho_a S}\right)^2\frac{C_{p,k}(\varepsilon)^2+C_{p,\perp}(\varepsilon)^2}{C_{por}^2+C_{tra}^2}}$$

Comme $v_{va}^2 = v_p^2+v_v^2+2v_p v_v\cos\theta$, on retrouve la relation (5) :

$$\boxed{v_p^2+v_v^2+2v_p v_v\cos\theta = \lambda_1 v_p^2}$$

### Q11
#### Solution

D'après la relation (5) :

$$\lambda_1 = \frac{v_p^2+v_v^2+2v_p v_v\cos\theta}{v_p^2} = 1+\left(\frac{v_v}{v_p}\right)^2+2\frac{v_v}{v_p}\cos\theta$$

Si $0<\theta<\pi/2$, alors $\cos\theta>0$ et les deux termes ajoutés à 1 sont strictement positifs :

$$\boxed{\lambda_1 > 1}$$

### Q12
#### Solution

Posons $u = v_p/v_v$ et $c = \cos\theta$. La relation (5) s'écrit $(\lambda_1-1)u^2-2cu-1 = 0$, dont la racine positive est :

$$u = \frac{c+\sqrt{c^2+\lambda_1-1}}{\lambda_1-1}$$

La condition $v_p > v_v$ équivaut à $u>1$, soit $\sqrt{c^2+\lambda_1-1} > \lambda_1-1-c$. En élevant au carré (valide dès que le membre de droite est positif, et automatique sinon) :

$$c^2+\lambda_1-1 > (\lambda_1-1)^2-2c(\lambda_1-1)+c^2$$

ce qui se simplifie en $\lambda_1 < 2+2c$ :

$$\boxed{v_p > v_v \iff \cos\theta > \frac{\lambda_1-2}{2}}$$

### Q13
#### Solution

D'après Q12, $v_p = v_v\dfrac{\cos\theta+\sqrt{\cos^2\theta+\lambda_1-1}}{\lambda_1-1}$. À $\lambda_1$ fixé, cette fonction est croissante en $\cos\theta$, car :

$$\frac{d}{dc}\left[\frac{c+\sqrt{c^2+\lambda_1-1}}{\lambda_1-1}\right] = \frac{1}{\lambda_1-1}\left[1+\frac{c}{\sqrt{c^2+\lambda_1-1}}\right] > 0$$

La vitesse est donc maximale pour $\cos\theta$ maximal, c'est-à-dire $\theta$ le plus petit possible :

$$\boxed{\theta\to 0\ \text{(navigation au plus près du vent)},
\qquad v_{p,\max} = \frac{v_v(1+\sqrt{\lambda_1})}{\lambda_1-1} = \frac{v_v}{\sqrt{\lambda_1}-1}}$$

### Q14
#### Solution

À $\theta$ fixé, posons $a = \lambda_1-1>0$ et $c=\cos\theta$. La vitesse $v_p = v_v\dfrac{c+\sqrt{c^2+a}}{a}$ a pour dérivée par rapport à $a$ :

$$\frac{d}{da}\left[\frac{c+\sqrt{c^2+a}}{a}\right] = -\frac{1}{a^2}\left[\frac{\sqrt{c^2+a}}{2}+c+\frac{c^2}{2\sqrt{c^2+a}}\right] < 0$$

$v_p$ est donc décroissante en $\lambda_1$ : la vitesse maximale s'obtient pour la plus petite valeur admissible de $\lambda_1$ :

$$\boxed{\lambda_1\to 1^+\ \text{(traînée de la planche minimale, voile la plus portante)}}$$

Dans ce modèle, $v_p\to+\infty$ quand $\lambda_1\to1^+$ : le modèle cesse alors d'être valable ; en pratique, $\lambda_1>1$ et l'on minimise $\lambda_1$.

## Partie II.A — Les équations de la vague linéaire

### Q15
#### Solution

Bilan de matière dans le volume fixe $d\tau = dx\,dy\,dz$ pendant $dt$ : la variation de la masse contenue égale la masse nette entrante par les faces. Les flux selon $y$ se compensent par invariance, d'où :

$$\frac{\partial\rho}{\partial t}\,d\tau\,dt = -\left[\frac{\partial(\rho u_x)}{\partial x}+\frac{\partial(\rho u_z)}{\partial z}\right]d\tau\,dt$$

$$\boxed{\frac{\partial\rho}{\partial t}+\frac{\partial(\rho u_x)}{\partial x}+\frac{\partial(\rho u_z)}{\partial z} = 0}$$

### Q16
#### Solution

Si le fluide est incompressible, $\rho$ est constante et la relation précédente se réduit à :

$$\boxed{\frac{\partial u_x}{\partial x}+\frac{\partial u_z}{\partial z} = 0\quad\text{c'est-à-dire}\quad \vec{\nabla}\cdot\vec{u} = \vec{0}}$$

### Q17
#### Solution

Avec $\vec{u} = \vec{\nabla}\varphi$, la condition $\vec{\nabla}\cdot\vec{u}=0$ s'écrit :

$$\boxed{\Delta\varphi = \frac{\partial^2\varphi}{\partial x^2}+\frac{\partial^2\varphi}{\partial z^2} = 0}$$

(équation de Laplace).

### Q18
#### Solution

Pour un écoulement irrotationnel, $(\vec{u}\cdot\vec{\nabla})\vec{u} = \vec{\nabla}(u^2/2)$. Avec $\vec{g} = -g\vec{e}_z$ ($g>0$), l'équation d'Euler (6) devient :

$$\rho\frac{\partial\vec{u}}{\partial t}+\rho\vec{\nabla}\frac{u^2}{2} = -\rho g\vec{e}_z-\vec{\nabla}p$$

Comme $\vec{u}=\vec{\nabla}\varphi$, $\frac{\partial\vec{u}}{\partial t} = \vec{\nabla}\frac{\partial\varphi}{\partial t}$, et chaque terme est un gradient :

$$\vec{\nabla}\left(\frac{\partial\varphi}{\partial t}+\frac{u^2}{2}+gz+\frac{p}{\rho}\right) = \vec{0}$$

$$\boxed{\frac{\partial\varphi}{\partial t}+\frac{u^2}{2}+gz+\frac{p}{\rho} = f(t)}$$

En régime stationnaire ($\partial\varphi/\partial t = 0$), on retrouve le **théorème de Bernoulli** : $p+\frac{1}{2}\rho u^2+\rho g z = \text{constante}$.

### Q19
#### Solution

Un point matériel de la surface libre $z=\eta(x,t)$ y reste : $\frac{D}{Dt}(z-\eta)=0$, soit $u_z-\frac{\partial\eta}{\partial t}-u_x\frac{\partial\eta}{\partial x}=0$ évalué en $z=\eta$ :

$$\boxed{u_z(x,z=\eta,t) = \frac{\partial\eta}{\partial t}+u_x\frac{\partial\eta}{\partial x}}$$

### Q20
#### Solution

À la surface libre, la pression vaut la pression atmosphérique (on néglige la tension superficielle) :

$$\boxed{p(x,z=\eta,t) = p_0}$$

En reportant dans l'équation de Q18 avec $f(t)=f_0 = p_0/\rho$ :

$$\frac{\partial\varphi}{\partial t}+\frac{u^2}{2}+g\eta+\frac{p_0}{\rho} = \frac{p_0}{\rho}$$

d'où la seconde condition de surface libre (le signe est celui qui assure $\omega^2>0$ en Q24) :

$$\boxed{\eta = -\frac{1}{g}\left(\frac{\partial\varphi}{\partial t}+\frac{u^2}{2}\right)_{z=\eta}}$$

### Q21
#### Solution

En posant $\varphi = X(x,t)Z(z)$, l'équation de Laplace donne :

$$\frac{X''}{X} = -\frac{Z''}{Z} = -\mu$$

avec $\mu$ constante (indépendante de $x$, $z$ et $t$). La solution en $x$ étant sinusoïdale, on pose $\mu = k^2 > 0$ :

$$\boxed{\frac{\partial^2 X}{\partial x^2} = -k^2 X \qquad \frac{d^2 Z}{dz^2} = k^2 Z}$$

### Q22
#### Solution

La condition cinématique (8) linéarisée en $z=0$ est $\frac{\partial\varphi}{\partial z}\big|_{z=0} = \frac{\partial\eta}{\partial t}$. Avec $\eta = A\cos(kx-\omega t)$ et $\varphi = XZ$ :

$$X\,Z'(0) = A\omega\sin(kx-\omega t)$$

ce qui est réalisé en prenant :

$$\boxed{X(x,t) = \sin(kx-\omega t) \qquad\text{et}\qquad \frac{dZ}{dz}\bigg|_{z=0} = A\omega = \text{constante}}$$

### Q23
#### Solution

$Z'' = k^2Z$ avec la condition au fond $Z'(-H)=0$ (relation (7)) a pour solution $Z(z) = C\cosh[k(z+H)]$. La condition $Z'(0) = A\omega$ donne $kC\sinh(kH) = A\omega$ :

$$\boxed{Z(z) = \xi\,\frac{\cosh[k(z+H)]}{\sinh(kH)} \qquad\text{avec}\qquad \xi = \frac{A\omega}{k}}$$

La solution $\varphi(x,z,t) = X(x,t)Z(z)$ est la « vague linéaire ».

### Q24
#### Solution

La condition dynamique linéarisée en $z=0$ est $g\eta = -\frac{\partial\varphi}{\partial t}\big|_{z=0}$. Avec $\eta = A\cos(kx-\omega t)$ et $\varphi = \sin(kx-\omega t)Z(0)$ :

$$gA\cos(kx-\omega t) = \omega Z(0)\cos(kx-\omega t)$$

$$gA = \omega\,\xi\coth(kH) = \omega\,\frac{A\omega}{k}\coth(kH)$$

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

$$2\omega\frac{d\omega}{dk} = g\tanh(kH)+gkH\,\mathrm{sech}^2(kH)$$

En utilisant $g\tanh(kH) = \omega^2/k$ et $v_\varphi = \omega/k$ :

$$v_g = \frac{v_\varphi}{2}\left[1+\frac{kH}{\sinh(kH)\cosh(kH)}\right]$$

$$\boxed{v_g = \frac{v_\varphi}{2}\left[1+\frac{2kH}{\sinh(2kH)}\right] \qquad (n=2)}$$

Valeurs extrêmes du rapport $v_g/v_\varphi$ :

$$kH\to 0 :\ \frac{2kH}{\sinh(2kH)}\to 1 \ \Rightarrow\ \boxed{\frac{v_g}{v_\varphi}\to 1}$$

$$kH\to\infty :\ \frac{2kH}{\sinh(2kH)}\to 0 \ \Rightarrow\ \boxed{\frac{v_g}{v_\varphi}\to \frac{1}{2}}$$

### Q27
#### Solution

Par superposition, $\eta = \eta_1+\eta_2 = A\cos(k_1x-\omega_1t)+A\cos(k_2x-\omega_2t)$. Avec $\cos a+\cos b = 2\cos\frac{a+b}{2}\cos\frac{a-b}{2}$ :

$$\eta = 2A\cos\left(\frac{k_1+k_2}{2}x-\frac{\omega_1+\omega_2}{2}t\right)\cos\left(\frac{k_1-k_2}{2}x-\frac{\omega_1-\omega_2}{2}t\right)$$

 soit, pour $k_1<k_2$ et $\omega_1<\omega_2$ :

$$\boxed{\eta(x,t) = 2A\cos(kx-\omega t)\cos(k^0x-\omega^0t)}$$

avec :

$$k = \frac{k_2-k_1}{2},\qquad k^0 = \frac{k_1+k_2}{2},\qquad \omega = \frac{\omega_2-\omega_1}{2},\qquad \omega^0 = \frac{\omega_1+\omega_2}{2}$$

On a bien $k<k^0$ et $\omega<\omega^0$. À $t$ fixé, le profil est une **porteuse** de longueur d'onde $\lambda^0 = 2\pi/k^0$, modulée par une **enveloppe** de longueur d'onde $\lambda = 2\pi/k > \lambda^0$ (battements) :

```text
eta
 2A |    __          __          __
    |   /  \        /  \        /  \
  0 |--/----\------/----\------/----\----> x
    |  \    /      \    /      \    /
-2A |   \__/        \__/        \__/
    |<-------- lambda (enveloppe) -------->|
    |   <-- lambda^0 (porteuse) -->        |
```

## Partie II.B — De l'influence du fond

### Q28
#### Solution

Les lignes pointillées orthogonales aux vecteurs d'onde sont les **crêtes** de la vague, c'est-à-dire les lignes de phase constante $\vec{k}\cdot\vec{r}-\omega t = \text{constante}$.

La continuité du profil de vague à l'interface $x=0$, pour tout $y$ et tout $t$, impose :

$$A_1\cos(k_1 y\sin i_1-\omega t) = A_2\cos(k_2 y\sin i_2-\omega t)$$

ce qui exige d'une part $A_1 = A_2$ (amplitudes identiques) et d'autre part $k_1\sin i_1 = k_2\sin i_2$. En eau peu profonde ($kH\ll1$ dans les deux zones), la relation de dispersion $\omega^2\simeq gk^2H$ donne $k = \omega/\sqrt{gH}$, donc $k_2/k_1 = \sqrt{H_1/H_2}$ :

$$\boxed{\frac{\sin i_1}{\sin i_2} = \frac{k_2}{k_1} = \sqrt{\frac{H_1}{H_2}} = f\!\left(\frac{H_1}{H_2}\right)\quad\text{avec}\quad f(x)=\sqrt{x}}$$

(C'est la loi de Snell-Descartes $\sin i/v_\varphi = \text{constante}$, avec $v_\varphi=\sqrt{gH}$ en eau peu profonde.)

### Q29
#### Solution

À l'approche du rivage, la profondeur $H$ diminue, donc $k$ augmente et :

$$\sin i_2 = \sin i_1\sqrt{\frac{H_2}{H_1}} < \sin i_1$$

**L'angle $i_2$ diminue : le vecteur d'onde se rapproche de la normale au rivage (l'axe $x$).** Pour une variation continue de la profondeur, la direction de propagation tourne continûment vers la normale à la côte : les vagues abordent le rivage avec leurs crêtes de plus en plus parallèles à la côte.

### Q30
#### Solution

Par unité de longueur d'interface, le flux d'énergie incident vaut $E_{m1}v_{g1}\cos i_1$ et le flux transmis $E_{m2}v_{g2}\cos i_2$. L'absence de dissipation et d'onde réfléchie impose leur égalité :

$$\frac{1}{2}\rho g A_1^2\,v_{g1}\cos i_1 = \frac{1}{2}\rho g A_2^2\,v_{g2}\cos i_2$$

$$\boxed{\frac{A_2}{A_1} = \sqrt{\frac{v_{g1}\cos i_1}{v_{g2}\cos i_2}} \;\simeq\; \sqrt{\frac{v_{g1}}{v_{g2}}}}$$

La seconde expression vaut en incidence quasi normale ($\cos i\simeq 1$), configuration de l'énoncé où la vague se propage selon $(O,\vec{e}_x)$.

En eau peu profonde, $v_g = \sqrt{gH}$ : à l'abord du rivage $H$ diminue, donc $v_{g2}<v_{g1}$ et :

$$\boxed{A_2 > A_1 : \text{l'amplitude croît à l'approche du rivage}\quad (A\propto v_g^{-1/2}\propto H^{-1/4})}$$

C'est le phénomène de *shoaling* : la vague ralentit, se redresse (Q29, $\vec{k}$ se rapproche de la normale au rivage) et son amplitude augmente, l'énergie se concentrant sur un front de plus en plus étroit, jusqu'au déferlement. Ce résultat est cohérent avec Q28 : même cause (ralentissement $v_\varphi=\sqrt{gH}$), la réfraction tourne les crêtes parallèlement au rivage pendant que l'amplitude croît.

## Bilan

- **Partie I (planche à voile)** : modèle cinétique $N=\rho_a S v_v\tau/m$, $\vec{F}=\rho_a S v_v^2\vec{e}_x$ ; vent arrière : vent apparent $v_{va}=v_v-v_p$ et $v_p = v_v/(1+\sqrt{K}) < v_v$ (jamais plus vite que le vent) ; au près : $v_{va}^2 = v_v^2+v_p^2+2v_v v_p\cos\theta$, $\lambda_1 = (\rho_e S_p/(\rho_a S))^2(C_{p,k}^2+C_{p,\perp}^2)/(C_{por}^2+C_{tra}^2) > 1$, $v_p>v_v \iff \cos\theta > (\lambda_1-2)/2$, vitesse maximale au plus près du vent ($\theta\to0$) pour $\lambda_1$ minimal ($\lambda_1\to1^+$).
- **Vague linéaire** : conservation $\partial_t\rho+\vec{\nabla}\cdot(\rho\vec{u})=0$, incompressible $\vec{\nabla}\cdot\vec{u}=0$, $\Delta\varphi=0$ ; conditions de surface (cinématique $\partial_z\varphi=\partial_t\eta$, dynamique $g\eta=-\partial_t\varphi$ en $z=0$) ; $Z(z)\propto\cosh[k(z+H)]$ ; dispersion $\omega^2 = gk\tanh(kH)$ ; $v_\varphi=\sqrt{g\tanh(kH)/k}$ ($\sqrt{gH}$ en eau peu profonde, $\sqrt{g/k}$ en eau profonde) ; $v_g=(v_\varphi/2)[1+2kH/\sinh(2kH)]$, rapport $v_g/v_\varphi\in[1/2,1]$ ; battements : $k^0=(k_1+k_2)/2$, $k=|k_1-k_2|/2$.
- **Influence du fond** : loi de Snell $\sin i_1/\sin i_2=\sqrt{H_1/H_2}$ (eau peu profonde), réfraction vers la normale au rivage, amplitude $A_2/A_1=\sqrt{v_{g1}\cos i_1/(v_{g2}\cos i_2)}\simeq\sqrt{v_{g1}/v_{g2}}$, qui croît à l'abord du rivage ($A\propto H^{-1/4}$).
- **Limites** : figures 1–4 non lisibles dans l'extraction texte → méthodes données, résultats déductibles du texte ; détail dans la revue.
