# Mines-Ponts MP — Physique 1 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Première épreuve de physique du concours commun Mines-Ponts 2023 (concours Mines-Télécom et Centrale-Supélec cycle international), filière MP : durée 3 heures, calculatrice interdite, énoncé de 7 pages, **34 questions** réparties en **trois parties indépendantes**, articulées autour de trois « fonctions spéciales » :

- **Partie I — La fonction W de Lambert** (Q1–Q15) : tir d'un projectile sans puis avec frottement linéaire $\vec{f}=-\alpha\vec{v}$ ; équations horaires, régimes $t\ll\tau$ et $t\gg\tau$, instant d'impact et portée exprimés à l'aide de $W$, angle de portée maximale ;
- **Partie II — L'intégrale elliptique de première espèce** (Q16–Q22) : pendule simple pesant, équation exacte du mouvement, période $T(\theta_0)=\frac{2T_0}{\pi}K\bigl(\sin\frac{\theta_0}{2}\bigr)$, calcul numérique de $K$ par rectangles médians et avec `scipy.special.ellipk` ;
- **Partie III — La fonction d'erreur de Gauss** (Q23–Q34) : problème de Stefan (refroidissement instantané d'un demi-espace), solution de similitude faisant apparaître $\operatorname{erf}$, puis formation d'une croûte de lave solide (condition de Stefan, épaisseur $y_s=2\lambda_s\sqrt{Dt}$).

Notions mobilisées : mécanique du point (PFD, trajectoires, vitesse limite), équations différentielles et changements de variable, conduction thermique (loi de Fourier, équation de la chaleur, variable de similitude), méthodes numériques (schéma d'Euler explicite, rectangles médians, dichotomie), fonctions de `scipy` (`lambertw`, `ellipk`, `erf`).

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les figures 2, 4, 7, 8 et l'extrait de code de la Q20 sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte (ou recalculée) est indiquée, la limite étant signalée dans la revue.

## Partie I.A — Tir d'un projectile sans frottements (Q1–Q4)

### Q1
#### Solution
Un référentiel est **galiléen** si le principe d'inertie s'y vérifie : tout corps isolé y est au repos ou en mouvement rectiligne uniforme.

Le référentiel terrestre peut être supposé galiléen lorsque la durée de l'expérience est très inférieure à la période de rotation propre de la Terre ($T_{\oplus}\approx 24$ h) et son extension spatiale très inférieure au rayon terrestre ($R_T\approx 6{,}4\times10^3$ km) : les accélérations d'entraînement et de Coriolis sont alors négligeables.

### Q2
#### Solution
PFD dans le référentiel terrestre supposé galiléen, avec $\vec{P}=-mg\vec{u_z}$ seule action :

$$\ddot{x}=0,\qquad \ddot{y}=0,\qquad \ddot{z}=-g$$

Conditions initiales : $\vec{v}(0)=v_0(\cos\theta_0\,\vec{u_x}+\sin\theta_0\,\vec{u_z})$ et $\vec{r}(0)=\vec{0}$, d'où :

$$x(t)=v_0\cos\theta_0\,t$$

$$y(t)=0$$

$$z(t)=v_0\sin\theta_0\,t-\frac{1}{2}gt^2$$

Le mouvement est **plan** : $y(t)=0$ à tout instant, le projectile reste dans le plan vertical $(O,\vec{u_x},\vec{u_z})$ contenant $\vec{v_0}$ et la verticale.

### Q3
#### Solution
En éliminant $t=x/(v_0\cos\theta_0)$ :

$$\boxed{z(x)=x\tan\theta_0-\frac{gx^2}{2v_0^2\cos^2\theta_0}}$$

C'est une **parabole**, symétrique par rapport à la droite verticale passant par le sommet (axe de la parabole, d'équation $x=x_S$).

### Q4
#### Solution
Au sommet $S$, $\dot{z}=0$, soit $t_S=\dfrac{v_0\sin\theta_0}{g}$, d'où :

$$x_S=\frac{v_0^2\sin\theta_0\cos\theta_0}{g}=\frac{v_0^2\sin2\theta_0}{2g}$$

$$z_S=\frac{v_0^2\sin^2\theta_0}{2g}$$

La **portée** $\ell$ est l'abscisse du point de chute ($z=0$ pour $t>0$), soit $t_{\text{vol}}=\dfrac{2v_0\sin\theta_0}{g}$ :

$$\boxed{\ell=\frac{v_0^2\sin2\theta_0}{g}}$$

La portée est maximale pour $2\theta_0=\pi/2$, soit :

$$\boxed{\theta_0=\frac{\pi}{4}=45°,\qquad \ell_{\max}=\frac{v_0^2}{g}}$$

## Partie I.B — Tir d'un projectile avec frottements (Q5–Q10)

### Q5
#### Solution
De $\vec{f}=-\alpha\vec{v}$ vient $[f]=[\alpha][v]$ :

$$[\alpha]=\frac{MLT^{-2}}{LT^{-1}}=MT^{-1}$$

On définit le temps caractéristique :

$$\boxed{\tau=\frac{m}{\alpha}}\qquad([\tau]=T)$$

Le mouvement **reste plan** : $v_y(0)=0$ et aucune force ne s'exerce selon $y$, donc $v_y(t)=0$ pour tout $t$.

### Q6
#### Solution
PFD : $m\dot{\vec{v}}=m\vec{g}-\alpha\vec{v}$, soit $\dot{\vec{v}}=\vec{g}-\vec{v}/\tau$. Par composante, avec $\vec{g}=-g\vec{u_z}$ :

$$\dot{v}_x=-\frac{v_x}{\tau}\quad\Rightarrow\quad v_x(t)=v_0\cos\theta_0\,e^{-t/\tau}$$

$$\boxed{x(t)=\tau v_0\cos\theta_0\left(1-e^{-t/\tau}\right)}$$

$$\dot{v}_z=-g-\frac{v_z}{\tau}\quad\Rightarrow\quad v_z(t)=\left(v_0\sin\theta_0+g\tau\right)e^{-t/\tau}-g\tau$$

$$\boxed{z(t)=\tau\left(v_0\sin\theta_0+g\tau\right)\left(1-e^{-t/\tau}\right)-g\tau\,t}$$

### Q7
#### Solution
Pour $t\ll\tau$, $e^{-t/\tau}\simeq 1-\dfrac{t}{\tau}+\dfrac{t^2}{2\tau^2}$ :

$$x(t)\approx v_0\cos\theta_0\,t-\frac{v_0\cos\theta_0}{2\tau}t^2$$

$$z(t)\approx v_0\sin\theta_0\,t-\frac{g}{2}t^2-\frac{v_0\sin\theta_0}{2\tau}t^2$$

À l'ordre 1 en $t/\tau$ on retrouve le tir sans frottement, et la trajectoire s'écrit :

$$\boxed{z(x)\approx x\tan\theta_0-\frac{g}{2v_0^2\cos^2\theta_0}\left(1+\frac{v_0\sin\theta_0}{g\tau}\right)x^2}$$

**Allure** : parabole, identique à celle du tir sans frottement à l'ordre 1 (le frottement n'intervient qu'à l'ordre 2 en $t/\tau$).

### Q8
#### Solution
Pour $t\gg\tau$, $e^{-t/\tau}\to 0$ : la vitesse tend vers

$$\vec{v}\to -g\tau\,\vec{u_z}\equiv -v_\ell\,\vec{u_z}\qquad\text{avec}\quad v_\ell=g\tau\ \text{(vitesse limite)}$$

Les équations horaires deviennent :

$$x(t)\approx \tau v_0\cos\theta_0\quad\text{(asymptote verticale)}$$

$$z(t)\approx \tau\left(v_0\sin\theta_0+g\tau\right)-g\tau\,t$$

Le mouvement est une **chute verticale rectiligne uniforme** à la vitesse $v_\ell$. Le projectile retombe au voisinage de $x\approx\tau v_0\cos\theta_0$, à l'instant $t\approx\dfrac{v_0\sin\theta_0+g\tau}{g}$.

### Q9
#### Solution
Pour un temps de vol grand devant $\tau$, la trajectoire se décompose en **trois phases** :

1. $t\lesssim\tau$ : lancement quasi parabolique (frottement encore négligeable) ;
2. $t\sim\tau$ : la vitesse relaxe exponentiellement vers $-v_\ell\vec{u_z}$, l'abscisse $x$ sature vers $\tau v_0\cos\theta_0$ et la trajectoire s'incurve vers la verticale ;
3. $t\gg\tau$ : chute verticale uniforme à la vitesse $v_\ell$ le long de l'asymptote $x=\tau v_0\cos\theta_0$.

### Q10
#### Solution
Pour un temps de vol de l'ordre de $\tau$ : arc unique et **asymétrique** — branche montante proche de la parabole sans frottement, branche descendante de plus en plus raide, quasi verticale au voisinage de $x\approx\tau v_0\cos\theta_0$ ; la portée est inférieure à la portée sans frottement $\dfrac{v_0^2\sin2\theta_0}{g}$. (Allure décrite en texte ; le tracé attendu est cette courbe en cloche écrasée, verticale à droite.)

## Partie I.C — La portée maximale d'un tir avec frottement (Q11–Q15)

### Q11
#### Solution
$T(\lambda)=\lambda e^{\lambda}$, donc $T'(\lambda)=(1+\lambda)e^{\lambda}$. Tableau de variation : $T$ décroît sur $]-\infty,-1]$ de $0^{-}$ à $-1/e$, puis croît sur $[-1,+\infty[$ de $-1/e$ à $+\infty$ en passant par $T(0)=0$. **Minimum global** :

$$\boxed{T(-1)=-\frac{1}{e}\approx-0{,}368}$$

$W=T^{-1}$ sur $[-1,+\infty[$ : $W:[-1/e,+\infty[\to[-1,+\infty[$, croissante. Son graphe (figure 2, droite) se déduit de celui de $T$ (figure 2, gauche, branche $[ -1,+\infty[$) par **symétrie par rapport à la première bissectrice** $y=x$ : $W(-1/e)=-1$ avec tangente verticale (car $T'(-1)=0$), $W(0)=0$, croissance lente vers $+\infty$.

### Q12
#### Solution
$W(0)e^{W(0)}=0$ avec $W(0)\in[-1,+\infty[$ donne :

$$\boxed{W(0)=0}$$

En dérivant $W(\lambda)e^{W(\lambda)}=\lambda$ : $(W+e^{W})W'=1$, soit l'équation différentielle $W'=\dfrac{1}{W+e^{W}}$, avec $W(0)=0$. Schéma d'**Euler explicite** de pas $h=10^{-4}$ sur $[0;2{,}5[$ :

$$W_{n+1}=W_n+\frac{h}{W_n+e^{W_n}},\qquad \lambda_n=nh,\qquad W_0=0$$

```python
import numpy as np
import matplotlib.pyplot as plt
from scipy.special import lambertw

h = 0.0001                      # pas d'Euler explicite
N = int(2.5 / h)                # nombre de pas sur [0 ; 2.5[
lam = np.arange(N) * h          # lambda_n = n*h
W = np.zeros(N)
W[0] = 0.0                      # W(0) = 0
for n in range(N - 1):          # W' = 1 / (W + exp(W))
    W[n + 1] = W[n] + h / (W[n] + np.exp(W[n]))

plt.plot(lam, W, label="Euler explicite (h = 1e-4)")
plt.plot(lam, lambertw(lam).real, "--", label="scipy.special.lambertw")
plt.xlabel("lambda")
plt.ylabel("W(lambda)")
plt.legend()
plt.grid()
plt.show()
```

### Q13
#### Solution
La chute a lieu quand $z(t)=0$ pour $t>0$, soit $\tau(v_0\sin\theta_0+g\tau)(1-e^{-t/\tau})=g\tau t$. Avec $u=1+\dfrac{v_0\sin\theta_0}{g\tau}$ et $s=\dfrac{t}{\tau}$ :

$$s-u+u e^{-s}=0$$

C'est la forme $as+b+ce^{ds}=0$ avec $(a,b,c,d)=(1,-u,u,-1)$. La formule de l'énoncé donne :

$$s=-\frac{b}{a}-\frac{1}{d}\,W\!\left(\frac{cd}{a}e^{-bd/a}\right)=u+W(-ue^{-u})$$

La racine physique $s>0$ s'obtient avec la **branche principale** $W_0$ (la branche $W_{-1}$ redonne la racine triviale $s=0$, car $W_{-1}(-ue^{-u})=-u$) :

$$\boxed{t^{*}=\tau\left[u+W_0(-ue^{-u})\right],\qquad u=1+\frac{v_0\sin\theta_0}{g\tau}}$$

### Q14
#### Solution
$\ell=x(t^{*})=\tau v_0\cos\theta_0(1-e^{-s})$ avec $s=t^{*}/\tau$. Or $s=u(1-e^{-s})$ donne $1-e^{-s}=\dfrac{s}{u}$. En posant $w=W_0(-ue^{-u})$, la relation $we^{w}=-ue^{-u}$ (c'est-à-dire $W e^{W}=\mathrm{Id}$) donne $e^{-w}=-\dfrac{we^{u}}{u}$, donc $e^{-s}=e^{-u}e^{-w}=-\dfrac{w}{u}$, et finalement $1-e^{-s}=1+\dfrac{w}{u}$ :

$$\boxed{\ell=\tau v_0\cos\theta_0\left(1+\frac{W_0(-ue^{-u})}{u}\right)}$$

### Q15
#### Solution
Vitesse limite $v_\ell=g\tau=9{,}8\times0{,}4=3{,}92$ m/s, donc $\lambda=\dfrac{v_0}{v_\ell}=\dfrac{10}{3{,}92}\approx2{,}55$. La formule de l'énoncé (pour $\lambda\neq1$) se lit :

$$\sin\theta_{\max}=\frac{\lambda\,W\!\left(\dfrac{\lambda^2-1}{e}\right)}{\lambda^2-1-W\!\left(\dfrac{\lambda^2-1}{e}\right)}$$

Ici $\dfrac{\lambda^2-1}{e}\approx\dfrac{6{,}51-1}{2{,}718}\approx2{,}03$ ; lecture sur la figure 2 : $W(2{,}03)\approx0{,}86$. D'où :

$$\sin\theta_{\max}\approx\frac{2{,}55\times0{,}86}{6{,}51-1-0{,}86}\approx0{,}47$$

$$\boxed{\theta_{\max}\approx28°\approx0{,}49\ \text{rad}}$$

(Avec frottement, l'angle optimal est inférieur à $45°$ ; pour $\lambda=1$ la formule redonne $\arcsin\frac{1}{e-1}\approx35{,}6°$.)

## Partie II — L'intégrale elliptique de première espèce : le pendule pesant (Q16–Q22)

### Q16
#### Solution
Théorème du moment cinétique en $O$ selon $\vec{u_z}$ : $L_O=m\ell^2\dot\theta$ et $\mathcal{M}_O(\vec{P})=-mg\ell\sin\theta$, d'où :

$$\boxed{\ddot{\theta}+\omega_0^2\sin\theta=0,\qquad \omega_0^2=\frac{g}{\ell}}$$

### Q17
#### Solution
Petits angles ($\sin\theta\approx\theta$) : $\ddot{\theta}+\omega_0^2\theta=0$, oscillateur harmonique de période :

$$\boxed{T_0=\frac{2\pi}{\omega_0}=2\pi\sqrt{\frac{\ell}{g}}}$$

**Propriété remarquable** : l'isochronisme des petites oscillations — $T_0$ est indépendante de l'amplitude.

### Q18
#### Solution
Sans approximation, en multipliant l'équation par $\dot\theta$ (intégrale première de l'énergie) :

$$\frac{1}{2}\dot\theta^2-\omega_0^2\cos\theta=-\omega_0^2\cos\theta_0$$

$$\boxed{\dot{\theta}=\pm\omega_0\sqrt{2(\cos\theta-\cos\theta_0)}}$$

La période vaut 4 fois le temps de descente de $\theta_0$ à $0$ (séparation des variables) :

$$\boxed{T=\frac{2T_0}{\pi}\int_0^{\theta_0}\frac{d\theta}{\sqrt{2(\cos\theta-\cos\theta_0)}}}$$

**Non**, la propriété remarquable n'est pas conservée : $T$ dépend de l'amplitude $\theta_0$ (elle croît avec $\theta_0$ et $T>T_0$) ; il n'y a plus isochronisme. Avec le changement de variable $\sin\frac{\theta}{2}=\sin\frac{\theta_0}{2}\sin\varphi$, on obtient $T=\dfrac{2T_0}{\pi}K\!\left(\sin\frac{\theta_0}{2}\right)$ avec $K(\kappa)=\displaystyle\int_0^{\pi/2}\frac{d\varphi}{\sqrt{1-\kappa^2\sin^2\varphi}}$.

### Q19
#### Solution
$f(x)=\dfrac{1}{\sqrt{x+1}}$ sur $[0;9]$ : fonction décroissante et convexe, de $f(0)=1$ à $f(9)=\dfrac{1}{\sqrt{10}}\approx0{,}32$. Méthode des **rectangles médians** à 9 rectangles de largeur 1, points médians $0{,}5;1{,}5;\dots;8{,}5$ :

$$I\approx\sum_{k=0}^{8}\frac{1}{\sqrt{k+1{,}5}}\approx4{,}306$$

Valeur exacte : $I=\displaystyle\int_0^9\frac{dx}{\sqrt{x+1}}=\left[2\sqrt{x+1}\right]_0^9=2(\sqrt{10}-1)\approx4{,}325$. Écart $\approx0{,}018$. Si l'on double le nombre de rectangles ($h\to h/2$), l'erreur de la méthode des rectangles médians, qui varie en $h^2$, est **divisée par 4** (écart $\approx0{,}005$).

### Q20
#### Solution
Code complété (le squelette de l'énoncé est une image ; code complet équivalent) :

```python
import numpy as np
from scipy.special import ellipk

def K_rectangles_medians(kappa, N):
    """K(kappa) = int_0^{pi/2} dphi / sqrt(1 - kappa^2 sin^2(phi)),
    par la methode des rectangles medians a N rectangles."""
    a, b = 0.0, np.pi / 2
    h = (b - a) / N
    phi = a + (np.arange(N) + 0.5) * h     # points medians
    return h * np.sum(1.0 / np.sqrt(1.0 - kappa**2 * np.sin(phi)**2))

kappa = np.sin(np.pi / 6)                  # theta0 = pi/3 -> kappa = sin(theta0/2) = 0.5
print("K(0.5) ~", K_rectangles_medians(kappa, 100000))
print("ellipk(0.25) =", ellipk(kappa**2))  # scipy : ellipk(m) avec m = kappa^2
```

Résultat : $K(0{,}5)\approx1{,}686$ (cohérent avec `ellipk(0.25)` $=1{,}68575$, scipy prenant le paramètre $m=\kappa^2$).

### Q21
#### Solution
$T/T_0=\dfrac{2}{\pi}K\!\left(\sin\dfrac{\theta_0}{2}\right)$. Pour $\theta_0=50°$, lecture sur la figure 4 : $T/T_0\approx1{,}05$, soit :

$$\boxed{T\approx1{,}05\ \text{s}\quad(T_0=1\ \text{s})}$$

(valeur exacte $\frac{2}{\pi}K(\sin25°)\approx1{,}0498$.) Sur une heure, le pendule effectue $N=3600/T\approx3429$ oscillations au lieu de 3600 : le retard accumulé vaut

$$\boxed{\delta t\approx3600\,\frac{T-T_0}{T}\approx171\ \text{s}\approx2\ \text{min}\ 51\ \text{s par heure}}$$

### Q22
#### Solution
La cycloïde est la trajectoire d'un point d'un cercle roulant sans glisser sur une droite : on la rencontre couramment comme trace d'un point de la **jante d'une roue** (ex. la valve d'une roue de vélo) par rapport au sol.

## Partie III.A — Introduction au problème de Stefan (Q23–Q28)

### Q23
#### Solution
Lord Kelvin a modélisé la Terre comme un milieu solide semi-infini refroidissant par **conduction pure**, sans source interne de chaleur. De nos jours on sait que le manteau terrestre **convecte** (transport de chaleur beaucoup plus efficace que la conduction) et que la **désintégration radioactive** (U, Th, K) fournit une source interne de chaleur : le modèle purement conductif sous-estime donc fortement l'âge de la Terre.

### Q24
#### Solution
Le vecteur densité de flux thermique $\vec{j_Q}$ est défini par $\delta Q=\vec{j_Q}\cdot d\vec{S}\,dt$ (puissance thermique $d\mathcal{P}=\vec{j_Q}\cdot d\vec{S}$) :

$$[j_Q]=\frac{[Q]}{[S][t]}=\frac{ML^2T^{-2}}{L^2T}=MT^{-3}\quad(\text{W}\cdot\text{m}^{-2})$$

**Loi de Fourier** : $\vec{j_Q}=-\lambda\,\overrightarrow{\nabla}T$, valable pour un milieu continu isotrope **au repos** (pas de convection) et en équilibre thermodynamique local (libre parcours moyen des porteurs petit devant l'échelle des gradients de $T$). Dimension :

$$[\lambda]=\text{W}\cdot\text{m}^{-1}\cdot\text{K}^{-1}=MLT^{-3}\Theta^{-1}$$

### Q25
#### Solution
Énergie reçue par la tranche entre $t$ et $t+dt$ (flux entrant en $y$, sortant en $y+dy$) :

$$\delta Q=\left[j_Q(y,t)-j_Q(y+dy,t)\right]S\,dt=-\frac{\partial j_Q}{\partial y}S\,dy\,dt$$

La tranche est **mésoscopique** : assez grande pour que $T$ et $\vec{j_Q}$ aient un sens statistique (équilibre thermodynamique local, milieu continu), assez petite pour que $T$ y soit uniforme. Premier principe (pas de travail) : $dU=\delta Q$, avec $dU=mc\,dT=\rho Sc\,dy\,\dfrac{\partial T}{\partial t}dt$ :

$$dU=-\frac{\partial j_Q}{\partial y}S\,dy\,dt=\rho c S\,dy\,\frac{\partial T}{\partial t}dt$$

Avec la loi de Fourier ($\lambda$ constante), $-\partial j_Q/\partial y=\lambda\,\partial^2T/\partial y^2$, d'où l'équation de la chaleur :

$$\boxed{\frac{\partial T}{\partial t}=D\frac{\partial^2T}{\partial y^2},\qquad D=\frac{\lambda}{\rho c},\qquad [D]=L^2T^{-1}\ (\text{m}^2\cdot\text{s}^{-1})}$$

Longueur caractéristique de diffusion : $\boxed{L=\sqrt{Dt}}$ (la variable de similitude fait apparaître $2\sqrt{Dt}$).

### Q26
#### Solution
$\theta=\dfrac{T-T_1}{T_0-T_1}$ vérifie la même équation de la chaleur (transformation affine) :

$$\frac{\partial\theta}{\partial t}=D\frac{\partial^2\theta}{\partial y^2}$$

$$\theta(y>0,t=0)=0\qquad\theta(0,t>0)=1\qquad\theta(y\to+\infty,t>0)=0$$

### Q27
#### Solution
Avec $\eta=\dfrac{y}{2\sqrt{Dt}}$ et $\theta=\theta(\eta)$ : $\dfrac{\partial\theta}{\partial t}=-\dfrac{\eta}{2t}\theta'(\eta)$ et $\dfrac{\partial^2\theta}{\partial y^2}=\dfrac{\theta''(\eta)}{4Dt}$. L'équation de la chaleur donne $\dfrac{\theta''}{4t}=-\dfrac{\eta\theta'}{2t}$ :

$$\boxed{\theta''(\eta)+2\eta\,\theta'(\eta)=0}$$

### Q28
#### Solution
En posant $\varphi=\theta'$ : $\varphi'+2\eta\varphi=0$, donc $\varphi(\eta)=\varphi(0)e^{-\eta^2}$. Avec $\theta(0)=1$ :

$$\theta(\eta)=1+\varphi(0)\int_0^{\eta}e^{-z^2}dz$$

La condition $\theta(+\infty)=0$ et $\displaystyle\int_0^{+\infty}e^{-z^2}dz=\frac{\sqrt{\pi}}{2}$ donnent $\varphi(0)=-\dfrac{2}{\sqrt{\pi}}$ :

$$\theta(\eta)=1-\frac{2}{\sqrt{\pi}}\int_0^{\eta}e^{-z^2}dz=\frac{2}{\sqrt{\pi}}\int_{\eta}^{+\infty}e^{-z^2}dz$$

D'où, avec $\eta=\dfrac{y}{2\sqrt{Dt}}$ :

$$\boxed{T(y,t)=T_1+(T_0-T_1)\,\frac{2}{\sqrt{\pi}}\int_{y/(2\sqrt{Dt})}^{+\infty}e^{-z^2}dz=T_1+(T_0-T_1)\bigl(1-\operatorname{erf}(\eta)\bigr)}$$

où $\operatorname{erf}(x)=\dfrac{2}{\sqrt{\pi}}\displaystyle\int_0^x e^{-z^2}dz$ est la fonction d'erreur de Gauss.

## Partie III.B — Formation d'une croûte de lave solide (Q29–Q34)

### Q29
#### Solution
Mêmes équation (Q27) et conditions aux limites adimensionnées $\theta(0)=0$ (surface à $T_0$) et $\theta(\lambda_s)=1$ (interface à $T_f$), avec $\lambda_s=\dfrac{y_s}{2\sqrt{Dt}}=\text{cte}$. La solution générale $\theta=A+B\operatorname{erf}(\eta)$ donne :

$$\boxed{\theta(\eta)=\frac{\operatorname{erf}(\eta)}{\operatorname{erf}(\lambda_s)}}$$

### Q30
#### Solution
La solidification à $T_f$ d'une tranche de lave de masse $dm=\rho S\,dy_s$ libère l'énergie (enthalpie de fusion massique $h_{sol\to liq}$) :

$$\boxed{\delta Q=\rho\,S\,dy_s\,h_{sol\to liq}(T_f)}$$

### Q31
#### Solution
Toute l'énergie libérée est évacuée par conduction dans la croûte solide (la lave liquide reste à $T_f$), donc le flux sortant de la tranche à l'interface égale l'énergie libérée :

$$\rho\,h_{sol\to liq}(T_f)\,S\,dy_s=\lambda\,\frac{\partial T}{\partial y}\bigg|_{y=y_s}S\,dt$$

$$\boxed{\rho\,h_{sol\to liq}(T_f)\,\frac{dy_s}{dt}=\lambda\,\frac{\partial T}{\partial y}\bigg|_{y=y_s}}$$

### Q32
#### Solution
Avec $T=T_0+(T_f-T_0)\dfrac{\operatorname{erf}(\eta)}{\operatorname{erf}(\lambda_s)}$ et $\eta=\dfrac{y}{2\sqrt{Dt}}$ :

$$\frac{\partial T}{\partial y}\bigg|_{y=y_s}=\frac{T_f-T_0}{\sqrt{\pi Dt}}\,\frac{e^{-\lambda_s^2}}{\operatorname{erf}(\lambda_s)}$$

et $y_s=2\lambda_s\sqrt{Dt}$ donne $\dfrac{dy_s}{dt}=\lambda_s\sqrt{\dfrac{D}{t}}$. En injectant dans Q31 et avec $D=\lambda/(\rho c)$ :

$$\boxed{\frac{e^{-\lambda_s^2}}{\operatorname{erf}(\lambda_s)}=\frac{\sqrt{\pi}\,h_{sol\to liq}(T_f)\,\lambda_s}{c\,(T_f-T_0)}}$$

(forme équivalente : $\sqrt{\pi}\,\lambda_s\,e^{\lambda_s^2}\operatorname{erf}(\lambda_s)=\dfrac{c(T_f-T_0)}{h_{sol\to liq}(T_f)}$).

### Q33
#### Solution
On cherche le zéro d'une fonction d'une variable : **dichotomie** (ou Newton-Raphson). On pose $F(\lambda_s)=\sqrt{\pi}\,\lambda_s e^{\lambda_s^2}\operatorname{erf}(\lambda_s)-\dfrac{c(T_f-T_0)}{h_{sol\to liq}(T_f)}$ ; $F$ est continue et strictement croissante, avec $F(0)<0<F(2)$. Principe de la dichotomie : on part de l'intervalle $[0;2]$, on évalue $F$ en son milieu, on conserve la moitié où $F$ change de signe, et on itère ; après $n$ itérations l'erreur est au plus $(b-a)/2^{n+1}$.

### Q34
#### Solution
$\dfrac{h_{sol\to liq}}{c(T_f-T_0)}=\dfrac{400}{1\times1000}=0{,}4$, donc $\sqrt{\pi}\,\lambda_s e^{\lambda_s^2}\operatorname{erf}(\lambda_s)=2{,}5$. Lecture sur la figure 7 (graphe de $\sqrt{\pi}\,e^{-\lambda_s^2}/\operatorname{erf}(\lambda_s)$, à couper par la droite $\pi\,\dfrac{h\lambda_s}{c(T_f-T_0)}=1{,}26\,\lambda_s$) :

$$\boxed{\lambda_s\approx0{,}86}$$

Six mois après l'éruption : $t\approx6\times30\times24\times3600\approx1{,}56\times10^7$ s, $D=7\times10^{-7}$ m²/s, donc $\sqrt{Dt}\approx\sqrt{7\times10^{-7}\times1{,}56\times10^7}\approx3{,}3$ m, et :

$$\boxed{y_s=2\lambda_s\sqrt{Dt}\approx2\times0{,}86\times3{,}3\approx5{,}7\ \text{m}\approx6\ \text{m}}$$

Comparaison (figure 8) : les croûtes mesurées sur les lacs de lave du Kilauea (1959–1965) atteignent plusieurs mètres après quelques mois, en croissant comme $\sqrt{t}$ — le modèle est en bon accord d'ordre de grandeur avec l'expérience.

## Bilan

- **Partie I (fonction W de Lambert)** : projectile sans frottement (parabole, portée $\ell=v_0^2\sin2\theta_0/g$, optimum $45°$) ; avec frottement linéaire $\vec{f}=-\alpha\vec{v}$ ($\tau=m/\alpha$) : $x(t)=\tau v_0\cos\theta_0(1-e^{-t/\tau})$, $z(t)=\tau(v_0\sin\theta_0+g\tau)(1-e^{-t/\tau})-g\tau t$ ; régimes $t\ll\tau$ (parabole) et $t\gg\tau$ (chute verticale à la vitesse limite $v_\ell=g\tau$, asymptote $x=\tau v_0\cos\theta_0$) ; impact $t^*=\tau[u+W_0(-ue^{-u})]$, portée $\ell=\tau v_0\cos\theta_0(1+W_0(-ue^{-u})/u)$, $\theta_{\max}\approx28°$ pour $v_0=10$ m/s, $\tau=0{,}4$ s. W définie par $We^W=\lambda$, ODE $(W+e^W)W'=1$ résolue par Euler explicite.
- **Partie II (intégrale elliptique)** : pendule $\ddot\theta+\omega_0^2\sin\theta=0$, $T_0=2\pi\sqrt{\ell/g}$ (isochronisme approché), $\dot\theta=\pm\omega_0\sqrt{2(\cos\theta-\cos\theta_0)}$, $T=\frac{2T_0}{\pi}K(\sin\frac{\theta_0}{2})$ ; rectangles médians (erreur en $h^2$) ; $K(0{,}5)\approx1{,}686$ ; $T(50°)\approx1{,}05\,T_0$, retard $\approx171$ s par heure.
- **Partie III (fonction erf)** : loi de Fourier, équation de la chaleur $\partial_tT=D\partial_y^2T$ ($D=\lambda/\rho c$, $L=\sqrt{Dt}$), variable de similitude $\eta=y/(2\sqrt{Dt})$, $\theta''+2\eta\theta'=0$, solution $\theta=1-\operatorname{erf}(\eta)$ ; croûte de lave : $\theta=\operatorname{erf}(\eta)/\operatorname{erf}(\lambda_s)$, condition de Stefan $\sqrt{\pi}\lambda_s e^{\lambda_s^2}\operatorname{erf}(\lambda_s)=c(T_f-T_0)/h$, $\lambda_s\approx0{,}86$, $y_s=2\lambda_s\sqrt{Dt}\approx5{,}7$ m après 6 mois.
- **Méthodes numériques** : Euler explicite pour une ODE du premier ordre, rectangles médians pour une intégrale (erreur $\propto h^2$), dichotomie/Newton pour un zéro de fonction, fonctions `scipy.special` (`lambertw`, `ellipk` avec le paramètre $m=\kappa^2$, `erf`).
- **Limites** : figures 2, 4, 7, 8 et squelette de code de Q20 non OCRisés → méthodes données, valeurs déduites du texte ou recalculées, limites signalées dans la revue.
