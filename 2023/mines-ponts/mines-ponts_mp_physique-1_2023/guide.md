# Mines-Ponts MP — Physique 1 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Première épreuve de physique du concours commun Mines-Ponts 2023 (Mines-Télécom, Centrale-Supélec cycle international), filière MP : **3 heures**, calculatrice interdite, 7 pages, **34 questions** en **trois parties indépendantes** autour de trois « fonctions spéciales » implémentées dans `scipy` :

- **Partie I — La fonction W de Lambert** (Q1–Q15) : balistique sans frottement (Q1–Q4), puis avec frottement linéaire $\vec{f}=-\alpha\vec{v}$ (Q5–Q10), enfin portée maximale via $W$ (Q11–Q15). Notions : PFD, équations horaires, vitesse limite, équation $at+b+ce^{dt}=0$ résolue par $W$, schéma d'Euler explicite.
- **Partie II — L'intégrale elliptique de première espèce** (Q16–Q22) : pendule pesant, équation exacte $\ddot\theta+\omega_0^2\sin\theta=0$, période exacte $T=\frac{2T_0}{\pi}K(\sin\frac{\theta_0}{2})$, intégration numérique de $K$ (rectangles médians, `ellipk`). Notions : moment cinétique, intégrale première, changement de variable, méthode des rectangles médians.
- **Partie III — La fonction d'erreur de Gauss** (Q23–Q34) : problème de Stefan (refroidissement d'un demi-espace), équation de la chaleur, variable de similitude, $\operatorname{erf}$ ; puis croûte de lave (condition de Stefan, racine par dichotomie). Notions : loi de Fourier, bilan thermique sur une tranche mésoscopique, EDP de la chaleur, conditions aux limites.

**Difficulté et gestion du temps** : 3 h pour 34 questions, soit environ 5 minutes par question — les trois parties étant indépendantes, il ne faut jamais rester bloqué longtemps. Questions « rapportant vite » : Q1–Q4 (balistique classique), Q5–Q6 (équations horaires), Q11–Q12, Q16–Q18, Q24–Q28, Q29–Q31. Les questions de lecture graphique (figures 2, 4, 7, 8) et de code (Q12, Q20) demandent de la méthode mais peu de calcul.

**Limite de la source** : extraction texte sans OCR ; les figures 2, 4, 7, 8 et le squelette de code de Q20 sont des images sans texte. Pour ces questions, la méthode est donnée et la réponse déductible du texte (ou recalculée) est indiquée, la limite étant signalée dans la revue.

## Partie I.A — Tir d'un projectile sans frottements (Q1–Q4)

Cette sous-partie est la balistique élémentaire : **rappel de cours** — dans un référentiel galiléen, le PFD s'écrit $m\vec{a}=\sum\vec{F}$ ; avec la seule pesanteur $\vec{P}=-mg\vec{u_z}$, les composantes sont découplées et chaque équation est du second ordre à coefficients constants. Le poids étant vertical, la composante horizontale de la vitesse est conservée et le mouvement est plan.

### Q1
> [!INDICATION]
> Qu'exige le principe d'inertie dans un référentiel galiléen ? Quelles sont les deux conditions usuelles (durée, distance) pour que le référentiel terrestre soit galiléen ?

#### Solution
Un référentiel est **galiléen** si le principe d'inertie s'y applique : tout corps isolé y est au repos ou en mouvement rectiligne uniforme. Le référentiel terrestre est une bonne approximation galiléenne quand la durée de l'expérience $\ll 24$ h (période de rotation propre) et l'extension spatiale $\ll R_T\approx6{,}4\times10^3$ km : accélérations d'entraînement et de Coriolis négligeables.

### Q2
> [!INDICATION]
> Appliquer le PFD avec la seule force de pesanteur ; écrire les trois composantes de l'accélération et intégrer deux fois avec les conditions initiales.

> [!INDICATION]
> Montrer que la coordonnée y reste nulle : le mouvement est-il plan ?

#### Solution
$\ddot{x}=0$, $\ddot{y}=0$, $\ddot{z}=-g$, avec $\vec{v}(0)=v_0(\cos\theta_0\vec{u_x}+\sin\theta_0\vec{u_z})$ :

$$x(t)=v_0\cos\theta_0\,t$$

$$y(t)=0$$

$$z(t)=v_0\sin\theta_0\,t-\frac{1}{2}gt^2$$

Le mouvement est **plan** : $y=0$ à tout instant, dans le plan vertical contenant $\vec{v_0}$.

> [!METHODE]
> Balistique sans frottement : une seule force verticale ⇒ composante horizontale de $\vec{v}$ constante, composante verticale en $-gt$ ; éliminer $t$ entre $x(t)$ et $z(t)$ pour la trajectoire.

### Q3
> [!INDICATION]
> Éliminer le temps entre les équations horaires : exprimer $t$ en fonction de $x$, remplacer dans $z(t)$.

#### Solution
$t=\dfrac{x}{v_0\cos\theta_0}$, d'où :

$$\boxed{z(x)=x\tan\theta_0-\frac{gx^2}{2v_0^2\cos^2\theta_0}}$$

C'est une **parabole** (polynôme du second degré en $x$), symétrique par rapport à son axe, la verticale passant par le sommet.

### Q4
> [!INDICATION]
> Sommet : annuler $\dot{z}$. Portée : écrire $z(t_{\text{vol}})=0$ pour $t>0$, puis $\ell=x(t_{\text{vol}})$. Optimiser $\ell(\theta_0)$.

#### Solution
$\dot{z}=0$ à $t_S=\dfrac{v_0\sin\theta_0}{g}$ :

$$x_S=\frac{v_0^2\sin2\theta_0}{2g}$$

$$z_S=\frac{v_0^2\sin^2\theta_0}{2g}$$

Chute : $t_{\text{vol}}=\dfrac{2v_0\sin\theta_0}{g}$, donc :

$$\boxed{\ell=\frac{v_0^2\sin2\theta_0}{g}}$$

Maximale pour $\sin2\theta_0=1$ :

$$\boxed{\theta_0=45°,\qquad \ell_{\max}=\frac{v_0^2}{g}}$$

## Partie I.B — Tir d'un projectile avec frottements (Q5–Q10)

**Rappel de cours** : une force de frottement fluide linéaire $\vec{f}=-\alpha\vec{v}$ s'écrit aussi $-\dfrac{m}{\tau}\vec{v}$ avec $\tau=m/\alpha$ ; l'équation $\dot{\vec{v}}=\vec{g}-\vec{v}/\tau$ se résout composante par composante (équation linéaire du premier ordre), la solution générale étant la somme de la solution particulière constante et d'un terme en $e^{-t/\tau}$.

### Q5
> [!INDICATION]
> Dimensionner $\alpha$ à partir de $\vec{f}=-\alpha\vec{v}$. Un temps caractéristique se construit comme un rapport masse/coefficient.

#### Solution
$[\alpha]=[f]/[v]=MT^{-1}$, et :

$$\boxed{\tau=\frac{m}{\alpha}}$$

Le mouvement reste **plan** : aucune force selon $y$ et $v_y(0)=0$, donc $v_y\equiv0$.

### Q6
> [!INDICATION]
> Écrire le PFD composante par composante ; chaque équation est linéaire du premier ordre en la vitesse. Condition initiale : vitesse de lancement.

> [!INDICATION]
> Intégrer une deuxième fois pour obtenir $x(t)$ et $z(t)$ (ne pas oublier les constantes d'intégration, fixées par $x(0)=z(0)=0$).

#### Solution
$\dot{v}_x=-v_x/\tau$ donne $v_x(t)=v_0\cos\theta_0e^{-t/\tau}$, puis :

$$\boxed{x(t)=\tau v_0\cos\theta_0\left(1-e^{-t/\tau}\right)}$$

$\dot{v}_z=-g-v_z/\tau$ donne $v_z(t)=(v_0\sin\theta_0+g\tau)e^{-t/\tau}-g\tau$, puis :

$$\boxed{z(t)=\tau(v_0\sin\theta_0+g\tau)\left(1-e^{-t/\tau}\right)-g\tau t}$$

> [!PIEGE]
> La vitesse limite n'est pas $g\tau$ en module sur les deux composantes : seule la composante verticale tend vers $-g\tau$ ; la composante horizontale tend vers 0.

### Q7
> [!INDICATION]
> Faire un développement limité de $e^{-t/\tau}$ à l'ordre 2 pour $t\ll\tau$. Éliminer ensuite $t$ pour obtenir $z(x)$.

#### Solution
$x(t)\approx v_0\cos\theta_0\,t-\dfrac{v_0\cos\theta_0}{2\tau}t^2$ et $z(t)\approx v_0\sin\theta_0\,t-\dfrac{g}{2}t^2-\dfrac{v_0\sin\theta_0}{2\tau}t^2$. À l'ordre 1, $x\approx v_0\cos\theta_0t$ et :

$$\boxed{z(x)\approx x\tan\theta_0-\frac{g}{2v_0^2\cos^2\theta_0}\left(1+\frac{v_0\sin\theta_0}{g\tau}\right)x^2}$$

**Allure** : parabole, identique au tir sans frottement à l'ordre 1.

### Q8
> [!INDICATION]
> Pour $t\gg\tau$, négliger $e^{-t/\tau}$. Quelle vitesse limite $v_\ell$ apparaît ? Quelle est alors la direction du mouvement ?

> [!INDICATION]
> Où retombe le projectile : résoudre $z(t)=0$ dans ce régime, puis évaluer $x$ à cet instant.

#### Solution
$v_x\to0$, $v_z\to-g\tau\equiv-v_\ell$ avec $v_\ell=g\tau$ : chute verticale uniforme. Alors :

$$x(t)\approx\tau v_0\cos\theta_0\qquad z(t)\approx\tau(v_0\sin\theta_0+g\tau)-g\tau t$$

Le projectile retombe en $\boxed{x\approx\tau v_0\cos\theta_0}$ à $t\approx\dfrac{v_0\sin\theta_0+g\tau}{g}$, le long de l'asymptote verticale $x=\tau v_0\cos\theta_0$.

### Q9
> [!INDICATION]
> Superposer les deux régimes précédents : décrire ce qui se passe pour $t\lesssim\tau$, $t\sim\tau$, $t\gg\tau$.

#### Solution
Trois phases : (1) lancement quasi parabolique ; (2) relaxation de $\vec{v}$ vers $-v_\ell\vec{u_z}$, saturation de $x$ vers $\tau v_0\cos\theta_0$, incurvation de la trajectoire vers la verticale ; (3) chute verticale uniforme à $v_\ell$ le long de l'asymptote $x=\tau v_0\cos\theta_0$.

### Q10
> [!INDICATION]
> Esquisse qualitative : une cloche asymétrique, verticale à droite. Comparer la portée à celle du tir sans frottement.

#### Solution
Arc unique asymétrique : branche montante proche de la parabole sans frottement, branche descendante de plus en plus raide (quasi verticale) au voisinage de $x\approx\tau v_0\cos\theta_0$ ; portée inférieure à $\dfrac{v_0^2\sin2\theta_0}{g}$. (Tracé décrit en texte.)

> [!METHODE]
> Frottement linéaire : penser « relaxation exponentielle de la vitesse vers la vitesse limite $\vec{v}_\ell=\vec{g}\tau$ » ; la trajectoire possède alors une asymptote verticale d'abscisse $\tau v_{x}(0)$.

## Partie I.C — La portée maximale d'un tir avec frottement (Q11–Q15)

**Rappel de cours** : la fonction $W$ de Lambert est la réciproque de $\lambda\mapsto\lambda e^{\lambda}$ restreinte à $[-1,+\infty[$ ; elle vérifie $W(x)e^{W(x)}=x$ et $(W(x)+e^{W(x)})W'(x)=1$. Toute équation de la forme $at+b+ce^{dt}=0$ ($a\neq0$) se ramène à $we^w=\text{cste}$ par le changement de variable $w=-(d t+b/a)$.

### Q11
> [!INDICATION]
> Étudier $T(\lambda)=\lambda e^{\lambda}$ : signe de $T'$, limites en $\pm\infty$, minimum. Le graphe de $W$ s'obtient par symétrie par rapport à la première bissectrice.

#### Solution
$T'(\lambda)=(1+\lambda)e^{\lambda}$ : $T$ décroît sur $]-\infty,-1]$, croît sur $[-1,+\infty[$, minimum global :

$$\boxed{T(-1)=-\frac{1}{e}\approx-0{,}368}$$

$W:[-1/e,+\infty[\to[-1,+\infty[$ est croissante, $W(-1/e)=-1$ (tangente verticale car $T'(-1)=0$), $W(0)=0$, croissance lente en $+\infty$ ; son graphe est le symétrique de celui de $T$ (branche $[ -1,+\infty[$) par rapport à $y=x$.

### Q12
> [!INDICATION]
> $W(0)$ se lit sur $We^W=0$. Dériver $We^W=\lambda$ pour obtenir l'EDO vérifiée par $W$, puis appliquer Euler explicite : $W_{n+1}=W_n+hF(\lambda_n,W_n)$.

#### Solution
$$\boxed{W(0)=0}$$

En dérivant $W(\lambda)e^{W(\lambda)}=\lambda$ : $(W+e^W)W'=1$, soit $W'=\dfrac{1}{W+e^W}$. Euler explicite, pas $h=10^{-4}$ :

$$W_{n+1}=W_n+\frac{h}{W_n+e^{W_n}}$$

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

> [!PIEGE]
> Au point de départ $\lambda=0$, $W=0$ mais le dénominateur vaut $W+e^W=1\neq0$ : pas de division par zéro. C'est en $-1/e$ que l'EDO diverge (tangente verticale de $W$).

### Q13
> [!INDICATION]
> Annuler $z(t)$ ; poser $u=1+\dfrac{v_0\sin\theta_0}{g\tau}$ et $s=t/\tau$ pour obtenir $s-u+ue^{-s}=0$, de la forme $as+b+ce^{ds}=0$. Appliquer la formule de l'énoncé.

> [!INDICATION]
> Deux racines réelles apparaissent : laquelle est physique ($t>0$) ? Quelle branche de $W$ faut-il prendre ?

#### Solution
$z(t)=0$ équivaut à $s-u+ue^{-s}=0$ avec $(a,b,c,d)=(1,-u,u,-1)$. La formule de l'énoncé donne $s=u+W(-ue^{-u})$ ; la racine $s>0$ correspond à la **branche principale** $W_0$ (la branche $W_{-1}$ redonne $W_{-1}(-ue^{-u})=-u$, soit la racine triviale $s=0$) :

$$\boxed{t^{*}=\tau\left[u+W_0(-ue^{-u})\right],\qquad u=1+\frac{v_0\sin\theta_0}{g\tau}}$$

> [!METHODE]
> Pour $we^w=c$ avec $c\in]-1/e,0[$, il y a deux solutions réelles : $W_0(c)\in]-1,0[$ et $W_{-1}(c)\in]-\infty,-1[$ ; choisir celle qui satisfait la condition physique (ici $t>0$).

### Q14
> [!INDICATION]
> $\ell=x(t^{*})=\tau v_0\cos\theta_0(1-e^{-s})$. Exprimer $1-e^{-s}$ avec $s=u(1-e^{-s})$, puis utiliser $We^W=\mathrm{Id}$ pour relier $e^{-s}$ à $W(-ue^{-u})$.

#### Solution
$1-e^{-s}=\dfrac{s}{u}$ ; avec $w=W_0(-ue^{-u})$, $we^w=-ue^{-u}$ donne $e^{-w}=-\dfrac{we^{u}}{u}$, donc $e^{-s}=e^{-u}e^{-w}=-\dfrac{w}{u}$ et $1-e^{-s}=1+\dfrac{w}{u}$ :

$$\boxed{\ell=\tau v_0\cos\theta_0\left(1+\frac{W_0(-ue^{-u})}{u}\right)}$$

### Q15
> [!INDICATION]
> Calculer la vitesse limite $v_\ell=g\tau$ et $\lambda=v_0/v_\ell$. La formule de l'énoncé exprime $\sin\theta_{\max}$ avec $W\!\left(\frac{\lambda^2-1}{e}\right)$ ; lire ce $W$ sur la figure 2.

#### Solution
$v_\ell=9{,}8\times0{,}4=3{,}92$ m/s, $\lambda=10/3{,}92\approx2{,}55$, $\dfrac{\lambda^2-1}{e}\approx2{,}03$, et sur la figure 2 : $W(2{,}03)\approx0{,}86$. Alors :

$$\sin\theta_{\max}=\frac{\lambda W\!\left(\frac{\lambda^2-1}{e}\right)}{\lambda^2-1-W\!\left(\frac{\lambda^2-1}{e}\right)}\approx\frac{2{,}55\times0{,}86}{6{,}51-1-0{,}86}\approx0{,}47$$

$$\boxed{\theta_{\max}\approx28°\approx0{,}49\ \text{rad}}$$

> [!PIEGE]
> Le frottement abaisse l'angle optimal en dessous de 45° (et la formule redonne $\arcsin\frac{1}{e-1}\approx35{,}6°$ pour $\lambda=1$, valeur annoncée par l'énoncé).

#### Compléments de cours — Partie I (balistique avec frottement linéaire et W de Lambert)

**Équations horaires avec $\vec{f}=-\alpha\vec{v}$.** La vitesse vérifie $\dot{\vec{v}}=\vec{g}-\vec{v}/\tau$ ($\tau=m/\alpha$) ; sa solution est $\vec{v}(t)=\vec{g}\tau+(\vec{v}_0-\vec{g}\tau)e^{-t/\tau}$ (relaxation exponentielle vers la vitesse limite $\vec{v}_\ell=\vec{g}\tau=-g\tau\vec{u_z}$). La position s'intègre : $\vec{r}(t)=\vec{g}\tau t+\tau(\vec{v}_0-\vec{g}\tau)(1-e^{-t/\tau})$.

**Fonction W de Lambert.** $W$ est la réciproque de $\lambda e^{\lambda}$ sur $[-1,+\infty[$ ; propriétés : $W(x)e^{W(x)}=x$, $W'(x)=\dfrac{1}{W(x)+e^{W(x)}}$ (pour $x\neq-1/e$), $W(0)=0$, $W(-1/e)=-1$. Sur $]-1/e,0[$ coexistent deux branches réelles $W_0\in]-1,0[$ et $W_{-1}\in]-\infty,-1[$. Toute équation $at+b+ce^{dt}=0$ ($a\neq0$) a pour solution $t=-\dfrac{b}{a}-\dfrac{1}{d}W\!\left(\dfrac{cd}{a}e^{-bd/a}\right)$.

**Euler explicite.** Pour $y'=F(x,y)$, $y(x_0)=y_0$ : $y_{n+1}=y_n+hF(x_n,y_n)$, erreur locale en $h^2$, erreur globale en $h$ (schéma d'ordre 1).

## Partie II — L'intégrale elliptique de première espèce : le pendule pesant (Q16–Q22)

**Rappel de cours** : théorème du moment cinétique en un point fixe $O$ : $\dfrac{dL_O}{dt}=\mathcal{M}_O(\vec{F})$ ; pour le pendule, $L_O=m\ell^2\dot\theta$. L'équation non linéaire s'intègre une première fois en multipliant par $\dot\theta$ (équivalent énergétique) : c'est l'intégrale première du mouvement.

### Q16
> [!INDICATION]
> Appliquer le théorème du moment cinétique en $O$ selon l'axe perpendiculaire au plan d'oscillation ; exprimer le moment du poids.

#### Solution
$L_O=m\ell^2\dot\theta$, $\mathcal{M}_O(\vec{P})=-mg\ell\sin\theta$ :

$$\boxed{\ddot{\theta}+\omega_0^2\sin\theta=0,\qquad \omega_0^2=\frac{g}{\ell}}$$

### Q17
> [!INDICATION]
> Linéariser $\sin\theta\approx\theta$ ; reconnaître un oscillateur harmonique et donner sa période.

#### Solution
$\ddot{\theta}+\omega_0^2\theta=0$ :

$$\boxed{T_0=2\pi\sqrt{\frac{\ell}{g}}}$$

**Propriété remarquable** : isochronisme des petites oscillations ($T_0$ indépendante de l'amplitude).

### Q18
> [!INDICATION]
> Multiplier l'équation par $\dot\theta$ et intégrer (intégrale première) ; utiliser la condition initiale $\dot\theta=0$ en $\theta=\theta_0$. Exprimer la période par séparation des variables (4 fois le temps de $\theta_0$ à 0).

#### Solution
$\frac{1}{2}\dot\theta^2-\omega_0^2\cos\theta=-\omega_0^2\cos\theta_0$ :

$$\boxed{\dot{\theta}=\pm\omega_0\sqrt{2(\cos\theta-\cos\theta_0)}}$$

$$\boxed{T=\frac{2T_0}{\pi}\int_0^{\theta_0}\frac{d\theta}{\sqrt{2(\cos\theta-\cos\theta_0)}}}$$

**Non** : $T$ dépend de $\theta_0$ (elle croît avec l'amplitude, $T>T_0$) ; l'isochronisme n'est pas conservé. Le changement de variable $\sin\frac{\theta}{2}=\sin\frac{\theta_0}{2}\sin\varphi$ ramène l'intégrale à $K(\kappa)=\displaystyle\int_0^{\pi/2}\dfrac{d\varphi}{\sqrt{1-\kappa^2\sin^2\varphi}}$ avec $\kappa=\sin\frac{\theta_0}{2}$.

### Q19
> [!INDICATION]
> Tracer $f(x)=\dfrac{1}{\sqrt{x+1}}$ sur $[0;9]$ (décroissante, convexe). 9 rectangles de largeur 1, hauteurs évaluées aux points médians $0{,}5;\dots;8{,}5$. Calculer la valeur exacte par une primitive.

> [!INDICATION]
> L'erreur de la méthode des rectangles médians varie comme $h^2$ : que devient l'écart si l'on double le nombre de rectangles ?

#### Solution
$I\approx\displaystyle\sum_{k=0}^{8}\dfrac{1}{\sqrt{k+1{,}5}}\approx4{,}306$ ; valeur exacte $I=[2\sqrt{x+1}]_0^9=2(\sqrt{10}-1)\approx4{,}325$ ; écart $\approx0{,}018$. En doublant le nombre de rectangles ($h\to h/2$), l'erreur, en $h^2$, est **divisée par 4** (écart $\approx0{,}005$).

### Q20
> [!INDICATION]
> Compléter la fonction : points médians de $[0,\pi/2]$ découpé en $N$ rectangles, intégrande $\dfrac{1}{\sqrt{1-\kappa^2\sin^2\varphi}}$, somme $\times h$. Pour $\theta_0=\pi/3$, $\kappa=\sin(\pi/6)=0{,}5$. Comparer à `scipy.special.ellipk` (qui prend le paramètre $m=\kappa^2$).

#### Solution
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

kappa = np.sin(np.pi / 6)                  # theta0 = pi/3 -> kappa = 0.5
print("K(0.5) ~", K_rectangles_medians(kappa, 100000))
print("ellipk(0.25) =", ellipk(kappa**2))  # scipy : ellipk(m) avec m = kappa^2
```

$K(0{,}5)\approx1{,}686$, cohérent avec `ellipk(0.25)` $=1{,}68575$.

> [!PIEGE]
> `scipy.special.ellipk` attend le **paramètre** $m=\kappa^2$, pas le module $\kappa$ : `ellipk(0.25)`, pas `ellipk(0.5)`.

### Q21
> [!INDICATION]
> $T/T_0=\frac{2}{\pi}K(\sin\frac{\theta_0}{2})$ : lire $T/T_0$ sur la figure 4 pour $\theta_0=50°$. Le retard sur une heure vaut $3600\times\dfrac{T-T_0}{T}$.

#### Solution
Pour $\theta_0=50°$, figure 4 : $T/T_0\approx1{,}05$ (valeur exacte $\frac{2}{\pi}K(\sin25°)\approx1{,}0498$) :

$$\boxed{T\approx1{,}05\ \text{s}}$$

Sur une heure (3600 s), le pendule fait $3600/T\approx3429$ oscillations au lieu de 3600 :

$$\boxed{\delta t\approx3600\,\frac{T-T_0}{T}\approx171\ \text{s}\approx2\ \text{min}\ 51\ \text{s}}$$

### Q22
> [!INDICATION]
> Définition géométrique de la cycloïde : trajectoire d'un point d'un cercle roulant sans glisser. Où la voit-on couramment ?

#### Solution
La cycloïde est la trajectoire d'un point d'un cercle roulant sans glisser sur une droite : trace d'un point de la **jante d'une roue** (ex. valve de roue de vélo) par rapport au sol.

#### Compléments de cours — Partie II (pendule pesant et intégrale elliptique)

**Intégrale première du pendule.** $\frac{1}{2}\dot\theta^2+\omega_0^2(1-\cos\theta)=\omega_0^2(1-\cos\theta_0)$ (énergie par unité de masse). La période exacte s'écrit $T=4\displaystyle\int_0^{\theta_0}\frac{d\theta}{\omega_0\sqrt{2(\cos\theta-\cos\theta_0)}}$ ; avec $\sin\frac{\theta}{2}=\kappa\sin\varphi$ ($\kappa=\sin\frac{\theta_0}{2}$) : $T=\frac{2T_0}{\pi}K(\kappa)$. Pour $\theta_0\to0$, $K(\kappa)\to\pi/2$ et l'on retrouve $T_0$. Développement : $T\approx T_0\left(1+\dfrac{\theta_0^2}{16}+\cdots\right)$.

**Rectangles médians.** Pour $\int_a^b f$, on découpe en $N$ intervalles de largeur $h=(b-a)/N$, et on somme $h\,f(\text{point médian})$. Erreur globale en $O(h^2)$ (méthode d'ordre 2), d'où une division par 4 de l'erreur quand $h$ est divisé par 2.

## Partie III.A — Introduction au problème de Stefan (Q23–Q28)

**Rappel de cours** : loi de Fourier $\vec{j_Q}=-\lambda\overrightarrow{\nabla}T$ ; bilan d'énergie sur une tranche mésoscopique $[y,y+dy]$ : $dU=\delta Q_{\text{reçue}}$, avec $dU=\rho c\,dy\,S\,\partial_tT\,dt$ ; on en déduit l'équation de la chaleur $\partial_tT=D\partial_y^2T$, $D=\lambda/(\rho c)$ (diffusion thermique, $[D]=\text{m}^2/\text{s}$, longueur de diffusion $\sqrt{Dt}$).

### Q23
> [!INDICATION]
> Kelvin a modélisé la Terre par conduction pure dans un solide, sans source interne. Quelles réalité géophysiques a-t-il ignorées ?

#### Solution
Kelvin a ignoré la **convection du manteau** (transport bien plus efficace que la conduction) et la **chaleur interne de radioactivité** (U, Th, K) : le modèle conductif pur sous-estime fortement l'âge de la Terre.

### Q24
> [!INDICATION]
> $\vec{j_Q}$ est défini par le flux de chaleur à travers une surface élémentaire : dimensionner [j_Q], puis la loi de Fourier donne [λ]. Quelles conditions d'application (milieu au repos, équilibre local) ?

#### Solution
$\delta Q=\vec{j_Q}\cdot d\vec{S}\,dt$ :

$$[j_Q]=MT^{-3}\quad(\text{W}\cdot\text{m}^{-2})$$

Loi de Fourier $\vec{j_Q}=-\lambda\overrightarrow{\nabla}T$, valable en milieu continu isotrope **au repos** et en équilibre thermodynamique local :

$$[\lambda]=\text{W}\cdot\text{m}^{-1}\cdot\text{K}^{-1}=MLT^{-3}\Theta^{-1}$$

### Q25
> [!INDICATION]
> Bilan de flux sur la tranche $[y,y+dy]$ : $\delta Q=[j_Q(y)-j_Q(y+dy)]Sdt$. Pourquoi « mésoscopique » ? Égaler $dU=\delta Q$ à $mc\,dT$, puis utiliser Fourier.

> [!INDICATION]
> Dimensionner D et reconnaître une longueur caractéristique en $\sqrt{Dt}$.

#### Solution
$$\delta Q=-\frac{\partial j_Q}{\partial y}S\,dy\,dt$$

Tranche mésoscopique : assez grande pour que $T$, $\vec{j_Q}$ aient un sens (équilibre local), assez petite pour que $T$ y soit uniforme. $dU=\delta Q=\rho cS\,dy\,\partial_tT\,dt$, et avec Fourier :

$$\boxed{\frac{\partial T}{\partial t}=D\frac{\partial^2T}{\partial y^2},\qquad D=\frac{\lambda}{\rho c}\quad(\text{m}^2/\text{s})}$$

Longueur caractéristique : $\boxed{L=\sqrt{Dt}}$ (la variable de similitude fait apparaître $2\sqrt{Dt}$).

### Q26
> [!INDICATION]
> $\theta=\dfrac{T-T_1}{T_0-T_1}$ est une transformation affine de $T$ : quelle équation vérifie-t-elle ? Lire les conditions aux limites sur $\theta$.

#### Solution
$$\frac{\partial\theta}{\partial t}=D\frac{\partial^2\theta}{\partial y^2}$$

$$\theta(y>0,t=0)=0\qquad\theta(0,t>0)=1\qquad\theta(+\infty,t>0)=0$$

### Q27
> [!INDICATION]
> Poser $\eta=\dfrac{y}{2\sqrt{Dt}}$ et supposer $\theta=\theta(\eta)$ : exprimer $\partial_t\theta$ et $\partial_y^2\theta$ en fonction de $\theta'$, $\theta''$, puis ramener l'équation de la chaleur à une EDO.

#### Solution
$\partial_t\theta=-\dfrac{\eta}{2t}\theta'(\eta)$, $\partial_y^2\theta=\dfrac{\theta''(\eta)}{4Dt}$ ; l'équation de la chaleur donne $\dfrac{\theta''}{4t}=-\dfrac{\eta\theta'}{2t}$ :

$$\boxed{\theta''(\eta)+2\eta\,\theta'(\eta)=0}$$

> [!METHODE]
> Problème sans échelle de longueur (milieu semi-infini, échelon de température) ⇒ chercher une **solution de similitude** $\theta(\eta)$ avec $\eta=\dfrac{y}{2\sqrt{Dt}}$ ; l'EDP se réduit à une EDO.

### Q28
> [!INDICATION]
> Poser $\varphi=\theta'$ : résoudre $\varphi'+2\eta\varphi=0$. Intégrer, utiliser $\theta(0)=1$ et $\theta(+\infty)=0$ avec $\int_0^{+\infty}e^{-z^2}dz=\sqrt{\pi}/2$. Exprimer le résultat avec erf.

#### Solution
$\varphi(\eta)=\varphi(0)e^{-\eta^2}$, $\theta(\eta)=1+\varphi(0)\displaystyle\int_0^\eta e^{-z^2}dz$ ; $\theta(+\infty)=0$ impose $\varphi(0)=-2/\sqrt{\pi}$ :

$$\theta(\eta)=1-\frac{2}{\sqrt{\pi}}\int_0^{\eta}e^{-z^2}dz=\frac{2}{\sqrt{\pi}}\int_{\eta}^{+\infty}e^{-z^2}dz$$

$$\boxed{T(y,t)=T_1+(T_0-T_1)\bigl(1-\operatorname{erf}(\eta)\bigr),\qquad \eta=\frac{y}{2\sqrt{Dt}}}$$

avec $\operatorname{erf}(x)=\dfrac{2}{\sqrt{\pi}}\displaystyle\int_0^x e^{-z^2}dz$.

## Partie III.B — Formation d'une croûte de lave solide (Q29–Q34)

**Rappel de cours** : problème de Stefan à une phase — la frontière solide/liquide $y_s(t)$ est inconnue ; on cherche une solution de similitude $\eta_s=\dfrac{y_s}{2\sqrt{Dt}}=\lambda_s$ constant, et la constante se fixe par le **bilan d'énergie à l'interface** (chaleur latente de solidification = flux conduit dans le solide).

### Q29
> [!INDICATION]
> Mêmes EDO qu'en Q27 ; conditions $\theta(0)=0$ (surface à $T_0$) et $\theta(\lambda_s)=1$ (interface à $T_f$). Solution générale $\theta=A+B\operatorname{erf}(\eta)$.

#### Solution
$$\boxed{\theta(\eta)=\frac{\operatorname{erf}(\eta)}{\operatorname{erf}(\lambda_s)}}$$

### Q30
> [!INDICATION]
> Énergie libérée par la solidification d'une masse $dm$ à la température de fusion : faire intervenir l'enthalpie massique de fusion.

#### Solution
$$\boxed{\delta Q=\rho\,S\,dy_s\,h_{sol\to liq}(T_f)}$$

### Q31
> [!INDICATION]
> Bilan d'énergie de la tranche qui se solidifie entre $t$ et $t+dt$ : énergie latente libérée = énergie évacuée par conduction à travers la croûte (loi de Fourier en $y_s$).

#### Solution
$$\rho h_{sol\to liq}(T_f)S\,dy_s=\lambda\frac{\partial T}{\partial y}\bigg|_{y=y_s}S\,dt$$

$$\boxed{\rho h_{sol\to liq}(T_f)\frac{dy_s}{dt}=\lambda\frac{\partial T}{\partial y}\bigg|_{y=y_s}}$$

### Q32
> [!INDICATION]
> Calculer $\partial_yT|_{y_s}$ avec le profil erf de Q29, et $dy_s/dt$ avec $y_s=2\lambda_s\sqrt{Dt}$. Injecter dans Q31 et utiliser $D=\lambda/(\rho c)$.

#### Solution
$$\frac{\partial T}{\partial y}\bigg|_{y_s}=\frac{T_f-T_0}{\sqrt{\pi Dt}}\frac{e^{-\lambda_s^2}}{\operatorname{erf}(\lambda_s)}\qquad\text{et}\qquad\frac{dy_s}{dt}=\lambda_s\sqrt{\frac{D}{t}}$$

D'où la condition de Stefan :

$$\boxed{\frac{e^{-\lambda_s^2}}{\operatorname{erf}(\lambda_s)}=\frac{\sqrt{\pi}h_{sol\to liq}(T_f)\lambda_s}{c(T_f-T_0)}}\qquad\text{(soit }\sqrt{\pi}\lambda_s e^{\lambda_s^2}\operatorname{erf}(\lambda_s)=\frac{c(T_f-T_0)}{h}\text{)}$$

### Q33
> [!INDICATION]
> On cherche $\lambda_s$ racine d'une équation du type $F(\lambda_s)=0$ : quelle méthode de recherche de zéro connaissez-vous ? Décrivez la dichotomie en deux ou trois phrases.

#### Solution
**Dichotomie** (ou Newton-Raphson). On pose $F(\lambda_s)=\sqrt{\pi}\lambda_s e^{\lambda_s^2}\operatorname{erf}(\lambda_s)-\dfrac{c(T_f-T_0)}{h}$ ; $F$ continue strictement croissante, $F(0)<0<F(2)$. On coupe l'intervalle initial $[0;2]$ en deux, on garde la moitié où $F$ change de signe, et on itère : après $n$ itérations, l'erreur est $\leq(b-a)/2^{n+1}$.

### Q34
> [!INDICATION]
> $h/(c(T_f-T_0))=400/(1\times1000)=0{,}4$ : résoudre graphiquement (figure 7) $\sqrt{\pi}\lambda_s e^{\lambda_s^2}\operatorname{erf}(\lambda_s)=2{,}5$. Puis $y_s=2\lambda_s\sqrt{Dt}$ avec $t=6$ mois et $D=7\times10^{-7}$ m²/s.

#### Solution
Figure 7 : $\lambda_s\approx0{,}86$. Avec $t\approx1{,}56\times10^7$ s : $\sqrt{Dt}\approx3{,}3$ m, donc :

$$\boxed{y_s=2\lambda_s\sqrt{Dt}\approx5{,}7\ \text{m}\approx6\ \text{m}}$$

Comparaison figure 8 : croûtes expérimentales du Kilauea de plusieurs mètres après des mois, en $\sqrt{t}$ — bon accord d'ordre de grandeur.

#### Compléments de cours — Partie III (Stefan, erf et croûte de lave)

**Problème de Stefan à une phase.** Demi-espace $y>0$ initialement à $T_1$, surface portée à $T_0$ à $t=0$ : solution de similitude $T=T_1+(T_0-T_1)\operatorname{erfc}\!\left(\dfrac{y}{2\sqrt{Dt}}\right)$ ; le profil thermique s'étale en $\sqrt{Dt}$ (pas d'échelle de longueur propre ⇒ variable de similitude $\eta=y/(2\sqrt{Dt})$). La fonction $\operatorname{erf}(x)=\frac{2}{\sqrt{\pi}}\int_0^x e^{-z^2}dz$ vaut $0$ en $0$, $1$ en $+\infty$, $\operatorname{erf}(x)\approx\frac{2x}{\sqrt{\pi}}$ au voisinage de 0.

**Croûte de lave (Stefan solide/liquide).** Dans la croûte $0\leq y\leq y_s(t)$ : $T=T_0+(T_f-T_0)\dfrac{\operatorname{erf}(\eta)}{\operatorname{erf}(\lambda_s)}$. Le bilan d'enthalpie à l'interface (chaleur latente = flux conduit) fixe $\lambda_s$ par $\sqrt{\pi}\lambda_s e^{\lambda_s^2}\operatorname{erf}(\lambda_s)=\dfrac{c(T_f-T_0)}{h_{sol\to liq}}=\dfrac{1}{\mathrm{Ste}}$ (nombre de Stefan $\mathrm{Ste}=h/(c\Delta T)$) ; l'épaisseur croît en $y_s=2\lambda_s\sqrt{Dt}\propto\sqrt{t}$.

**Recherche de zéro.** Dichotomie : sûre, erreur $\leq(b-a)/2^{n+1}$, mais lente ; Newton-Raphson : $x_{n+1}=x_n-f(x_n)/f'(x_n)$, quadratique au voisinage de la racine, mais exige une bonne valeur initiale.

## Bilan

**Méthodes à retenir** :

- Balistique avec frottement linéaire : $\tau=m/\alpha$, relaxation de $\vec{v}$ vers $\vec{v}_\ell=\vec{g}\tau$ en $e^{-t/\tau}$, asymptote verticale $x=\tau v_0\cos\theta_0$ ; régimes $t\ll\tau$ (parabole) et $t\gg\tau$ (chute verticale à $v_\ell$) (Q5–Q10).
- Fonction W de Lambert : $We^W=x$, deux branches sur $]-1/e,0[$, résolution de $at+b+ce^{dt}=0$, ODE $(W+e^W)W'=1$ et Euler explicite ; impact et portée $t^*=\tau[u+W_0(-ue^{-u})]$, $\ell=\tau v_0\cos\theta_0(1+W_0(-ue^{-u})/u)$ ; angle optimal $\theta_{\max}\approx28°$ pour les données de Q15 (Q11–Q15).
- Pendule pesant : $\ddot\theta+\omega_0^2\sin\theta=0$, $T_0=2\pi\sqrt{\ell/g}$ (isochronisme approché seulement), $T=\frac{2T_0}{\pi}K(\sin\frac{\theta_0}{2})$, $K$ par rectangles médians (erreur en $h^2$) ou `ellipk(m=\kappa^2)` ; $T(50°)\approx1{,}05T_0$, retard $\approx171$ s/heure (Q16–Q22).
- Conduction thermique : loi de Fourier, équation de la chaleur, $D=\lambda/(\rho c)$, $L=\sqrt{Dt}$, solution de similitude $\eta=y/(2\sqrt{Dt})$, $\theta=1-\operatorname{erf}(\eta)$ (Q24–Q28).
- Stefan / croûte de lave : $\theta=\operatorname{erf}(\eta)/\operatorname{erf}(\lambda_s)$, condition de Stefan $\sqrt{\pi}\lambda_s e^{\lambda_s^2}\operatorname{erf}(\lambda_s)=c(T_f-T_0)/h$ résolue par dichotomie, $\lambda_s\approx0{,}86$, $y_s=2\lambda_s\sqrt{Dt}\approx5{,}7$ m après 6 mois (Q29–Q34).

**Pré-requis à revoir** : PFD et trajectoires, équations différentielles linéaires du premier ordre, moment cinétique et intégrale première, séparation des variables, loi de Fourier et bilan thermique, EDP de la chaleur et similitude, méthodes numériques (Euler, rectangles médians, dichotomie/Newton), fonctions spéciales de `scipy`.

**Questions classiques transposables** : Q2–Q4 (balistique sans frottement), Q6 (vitesse limite), Q12 (Euler explicite + `lambertw`), Q13–Q14 (équation $at+b+ce^{dt}=0$), Q18 (période exacte du pendule), Q20 (rectangles médians + `ellipk`), Q27–Q28 (variable de similitude + erf), Q31–Q34 (condition de Stefan, racine par dichotomie).

**Limites** : les questions appuyées sur les figures 2, 4, 7, 8 (images non OCRisées) et sur le squelette de code de Q20 ont été traitées par la méthode et les valeurs déduites du texte ou recalculées ; la revue détaille ces limites.
