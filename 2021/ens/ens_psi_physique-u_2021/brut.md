# ENS PSI — Physique U 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | Claude Opus 5.5 | max · standard | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/e326ba083b599ded930a8522b8a8fb91c825c206#diff-d31f89af32232bb21769b737865798a2cc51333da3ae877d24f3bacc87aabb42) |

## Présentation du sujet

Épreuve de physique U de la filière PSI du concours des ENS, session 2021 : 6 heures, calculatrice interdite, applications numériques à un chiffre significatif. Le sujet suit une expérience de métrologie réalisée en 2012 au CNAM et au LNE : la détermination de la constante de Boltzmann par la mesure de la vitesse du son dans l'argon, tirée des fréquences de résonance acoustique d'une cavité sphérique d'environ 5 cm de rayon. Il compte 77 questions :

- **parties 1 et 2 (Q1–Q7)** : équation d'état, équations de l'acoustique à une dimension, célérité du son dans un gaz parfait ;
- **partie 3 (Q8–Q20)** : modes d'une cavité linéaire puis d'une cavité sphérique, ondes sphériques, équation $\tan x = x$ ;
- **partie 4 (Q21–Q30)** : modèle phénoménologique d'absorption, onde amortie, résonance d'une cavité avec pertes ;
- **partie 5 (Q31–Q62)** : budget d'incertitude, thermométrie à résistance de platine, pont à transformateur, mesure du rayon, microphone électrostatique, détection synchrone et exploitation d'une mesure réelle (figure 5) ;
- **partie 6 (Q63–Q77)** : effets systématiques (impuretés, isotopes, couche limite thermique, gaz réel).

Les schémas (pont, amplificateur du microphone, blocs de la figure 4) et la figure 5 ont été lus sur le PDF du sujet ; les lectures graphiques de Q61 et Q62 sont données avec leur précision. Comme dans l'énoncé, un signal $a(t) = A\cos(\omega t+\varphi)$ est représenté dans les parties 1 à 4 par $\underline a = Ae^{-i(\omega t+\varphi)}$. La relation (17) et la formule (24) utilisent au contraire $e^{+i\omega t}$ : c'est signalé là où cela compte.

## 1 — Introduction

### Q1
#### Solution
Pour un gaz parfait de $N$ atomes de masse $m$ dans un volume $V$, on a $P_0V = Nk_BT_0$ et $\rho_0 = Nm/V$. En éliminant $N/V$ :

$$\boxed{P_0=\frac{\rho_0\,k_B\,T_0}{m}}$$

c'est-à-dire $P_0 = n^*k_BT_0$, où $n^* = \rho_0/m$ est la densité particulaire.

## 2 — Équation acoustique

### Q2
#### Solution
La tranche comprise au repos entre $x$ et $x+\mathrm{d}x$ a pour volume $S\,\mathrm{d}x$. À l'instant $t$, ses faces sont en $x+u(x,t)$ et $x+\mathrm{d}x+u(x+\mathrm{d}x,t)$, donc

$$\mathrm{d}V=S\left[\mathrm{d}x+u(x+\mathrm{d}x,t)-u(x,t)\right]$$

soit $\mathrm{d}V = S\,\mathrm{d}x\,(1+\partial u/\partial x)$ : la variation relative de volume vaut $\partial u/\partial x$.

Pour une compression isentropique de faible amplitude, la définition de $\chi_S$ donne $\delta V/V = -\chi_S\,p$. D'où

$$\boxed{p=-\frac{1}{\chi_S}\,\frac{\partial u}{\partial x}}$$

Une dilatation ($\partial u/\partial x > 0$) abaisse bien la pression. La conservation de la masse de la tranche, $\rho\,\mathrm{d}V = \rho_0S\,\mathrm{d}x$, donne aussi au premier ordre $\rho-\rho_0 = -\rho_0\,\partial u/\partial x$.

### Q3
#### Solution
On applique le principe fondamental de la dynamique à la tranche, de masse constante $\rho_0S\,\mathrm{d}x$. En description lagrangienne, son accélération est $\partial^2u/\partial t^2 = \partial v/\partial t$. Elle subit la force $P(x,t)S$ sur sa face gauche et $-P(x+\mathrm{d}x,t)S$ sur sa face droite (pesanteur négligée, section égale à $S$ au premier ordre) :

$$\rho_0S\,\mathrm{d}x\,\frac{\partial v}{\partial t}=S\left[P(x,t)-P(x+\mathrm{d}x,t)\right]$$

Comme $P = P_0+p$ avec $P_0$ uniforme, le second membre vaut $-S\,\mathrm{d}x\,\partial p/\partial x$ :

$$\boxed{\rho_0\frac{\partial v}{\partial t}+\frac{\partial p}{\partial x}=0}$$

La différence entre dérivée particulaire et dérivée locale est du second ordre en amplitude : elle est négligée dans l'approximation acoustique.

### Q4
#### Solution
Avec $v = \partial u/\partial t$, l'équation (1) s'écrit

$$\rho_0\frac{\partial^2u}{\partial t^2}=-\frac{\partial p}{\partial x}$$

et, d'après Q2 avec $\chi_S$ uniforme, $-\partial p/\partial x = \chi_S^{-1}\,\partial^2u/\partial x^2$. Donc

$$\boxed{\frac{\partial^2u}{\partial x^2}-\rho_0\chi_S\frac{\partial^2u}{\partial t^2}=0}$$

C'est l'**équation de d'Alembert** (équation des ondes) à une dimension.

### Q5
#### Solution
Par identification avec $\partial^2u/\partial x^2 - c^{-2}\,\partial^2u/\partial t^2 = 0$ :

$$\boxed{c=\frac{1}{\sqrt{\rho_0\,\chi_S}}}$$

### Q6
#### Solution
Pour une évolution isentropique d'un gaz parfait (adiabatique réversible, $\gamma$ constant), la loi de Laplace s'écrit $PV^\gamma = \text{cste}$. En différentiant :

$$\frac{\mathrm{d}P}{P}+\gamma\,\frac{\mathrm{d}V}{V}=0$$

donc $(\partial V/\partial P)_S = -V/(\gamma P)$ et

$$\boxed{\chi_S=\frac{1}{\gamma P_0}}$$

Alors $c^2 = 1/(\rho_0\chi_S) = \gamma P_0/\rho_0$. Avec Q1, $P_0/\rho_0 = k_BT_0/m$ :

$$\boxed{c=\sqrt{\frac{k_BT_0\,\gamma}{m}}}$$

Application numérique pour l'argon à 25 °C : $k_BT/m = RT/M$ avec $M = 39{,}9\ \mathrm{g\,mol^{-1}}$, et $\gamma = 5/3$.

$$\begin{aligned}
\frac{RT}{M} &\approx \frac{8{,}3\times298}{0{,}040}\ \mathrm{m^2\,s^{-2}}\\
&\approx 6{,}2\times10^{4}\ \mathrm{m^2\,s^{-2}}
\end{aligned}$$

$$\begin{aligned}
c &\approx \sqrt{\tfrac53\times6{,}2\times10^{4}}\ \mathrm{m\,s^{-1}}\\
&\approx 3\times10^{2}\ \mathrm{m\,s^{-1}}
\end{aligned}$$

(plus précisément 322 m/s ; 308 m/s à 0 °C).

### Q7
#### Solution
- Dans un gaz parfait **monoatomique**, l'énergie interne se réduit à l'énergie cinétique de translation : $\bar C_V = 3R/2$ et $\bar C_P = 5R/2$, donc $\gamma = 5/3$ **exactement**, sans dépendance en température.
- Or $k_B = mc^2/(\gamma T_0)$ : la mesure de la célérité ne donne $k_B$ que si $\gamma$ est connu exactement. Pour un gaz polyatomique, le coefficient de Laplace dépend des degrés de liberté de rotation et de vibration et varie avec la température ; la relaxation de ces degrés de liberté rend en outre la propagation dispersive et absorbante.
- L'argon est un gaz noble : chimiquement inerte (pas de réaction avec les parois), facile à purifier, abondant et peu coûteux (environ 1 % de l'air). Sa masse élevée abaisse $c$ et les fréquences à mesurer. Sa masse moyenne se déduit de sa composition isotopique, qui se mesure (Q66).

## 3.1 — Mode stationnaire d'une cavité : cavité linéaire

### Q8
#### Solution
Une paroi d'impédance infinie reste immobile. Pour tout $t$ :

$$\begin{aligned}
v(0,t) &= 0\\
v(L,t) &= 0
\end{aligned}$$

Le champ $v = \partial u/\partial t$ vérifie lui aussi l'équation de d'Alembert. On cherche une onde stationnaire $v(x,t) = f(x)g(t)$. La séparation des variables donne $g''+\omega^2g = 0$ et $f''+k^2f = 0$ avec $k = \omega/c$, donc $f(x) = A\cos kx + B\sin kx$.

La condition en $x = 0$ impose $A = 0$. Celle en $x = L$ impose, pour une solution non nulle, $\sin kL = 0$, soit $kL = n\pi$ :

$$\boxed{\omega_n=\frac{n\pi c}{L}}$$

avec $n\in\mathbb N^*$ ($n = 0$ donne $\omega = 0$). Le mode s'écrit $v = V\sin(n\pi x/L)\cos(\omega_nt+\varphi)$ ; la pression, en $\cos(n\pi x/L)$, a un ventre sur chaque paroi.

### Q9
#### Solution
$\omega_1 = \pi c/L$ et $f_1 = c/(2L)$. Avec $c\approx 3\times10^2$ m/s (Q6) et $L = 0{,}10$ m :

$$\begin{aligned}
\omega_1 &\approx 1\times10^{4}\ \mathrm{rad\,s^{-1}}\\
f_1 &\approx 2\times10^{3}\ \mathrm{Hz}
\end{aligned}$$

(1,6 kHz avec $c = 322$ m/s, 1,5 kHz à 0 °C).

## 3.2 — Mode stationnaire d'une cavité : cavité sphérique

### Q10
#### Solution
Pour $p(r,t)$ indépendant de $\theta$ et $\varphi$, seul le premier terme de (6) subsiste :

$$\frac{1}{c^2}\frac{\partial^2p}{\partial t^2}=\frac{\partial^2p}{\partial r^2}+\frac{2}{r}\frac{\partial p}{\partial r}$$

Comme $\partial^2(rp)/\partial r^2 = r\,\partial^2p/\partial r^2+2\,\partial p/\partial r$, c'est équivalent à

$$\boxed{\frac{\partial^2(rp)}{\partial r^2}-\frac{1}{c^2}\frac{\partial^2(rp)}{\partial t^2}=0}$$

La grandeur $rp$ obéit à l'équation de d'Alembert à une dimension.

### Q11
#### Solution
On cherche $\underline p = f(r)e^{-i\omega t}$. D'après Q10, $g = rf$ vérifie

$$g''(r)+k^2g(r)=0$$

avec $k = \omega/c$ ($k>0$). Les solutions sont des combinaisons de $e^{ikr}$ et $e^{-ikr}$, d'où les deux solutions

$$\underline p_\pm(r,t)=\frac{e^{i(\pm kr-\omega t)}}{r}$$

avec

$$\boxed{k=\frac{\omega}{c}}$$

### Q12
#### Solution
- $\underline p_+$ a une phase constante sur $kr-\omega t = \text{cste}$, soit $r = ct+\text{cste}$ : c'est une **onde sphérique divergente**, émise depuis le centre et qui se propage vers les $r$ croissants à la célérité $c$.
- $\underline p_-$ est une **onde sphérique convergente**, qui se propage vers le centre.

L'amplitude en $1/r$ traduit la conservation de l'énergie : l'intensité moyenne décroît en $1/r^2$ et la puissance qui traverse une sphère de rayon $r$ ne dépend pas de $r$ (voir Q14).

### Q13
#### Solution
En notation complexe, (4) donne $-i\omega\rho_0\underline{\vec v} = -\overrightarrow{\mathrm{grad}}\,\underline p$, soit

$$\underline{\vec v}=\frac{1}{i\omega\rho_0}\,\frac{\partial\underline p}{\partial r}\,\vec e_r$$

Pour $\underline p_+$, $\partial_r\underline p_+ = (ik-1/r)\,\underline p_+$ et $(ik-1/r)/(i\omega\rho_0) = (1+i/(kr))/(\rho_0c)$. De même pour $\underline p_-$, avec $-ik$ au lieu de $ik$ :

$$\boxed{\underline{\vec v}_+=\frac{1}{\rho_0c}\left(1+\frac{i}{kr}\right)\frac{e^{i(kr-\omega t)}}{r}\,\vec e_r}$$

$$\boxed{\underline{\vec v}_-=-\frac{1}{\rho_0c}\left(1-\frac{i}{kr}\right)\frac{e^{i(-kr-\omega t)}}{r}\,\vec e_r}$$

Loin du centre ($kr\gg1$), on retrouve les relations d'onde plane progressive $\underline v_\pm = \pm\underline p_\pm/(\rho_0c)$.

### Q14
#### Solution
Pour deux grandeurs sinusoïdales, $\langle p\,v_r\rangle = \frac12\mathrm{Re}(\underline P\,\underline V^*)$, où $\underline P$ et $\underline V$ sont les amplitudes complexes :

$$\underline P(r)=\frac{a_+e^{ikr}+a_-e^{-ikr}}{r}$$

$$\underline V(r)=\frac{1}{\rho_0c\,r}\left[a_+\left(1+\frac{i}{kr}\right)e^{ikr}-a_-\left(1-\frac{i}{kr}\right)e^{-ikr}\right]$$

Dans le produit $\underline P\,\underline V^*$, les deux termes croisés valent $-w$ et $w^*$, avec $w = a_+a_-^*(1+i/(kr))e^{2ikr}$ : leur somme est imaginaire pure. Les termes carrés ont pour parties réelles $|a_+|^2$ et $-|a_-|^2$. Il reste

$$\mathrm{Re}\left(\underline P\,\underline V^*\right)=\frac{|a_+|^2-|a_-|^2}{\rho_0c\,r^2}$$

Le flux moyen de $\vec j$ à travers la sphère de rayon $r_0$ vaut donc

$$\boxed{\Phi=\frac{2\pi}{\rho_0c}\left(|a_+|^2-|a_-|^2\right)}$$

Il est indépendant de $r_0$, en particulier pour $r_0\ll c/\omega$.

En régime sinusoïdal établi, l'énergie contenue dans la boule de rayon $r_0$ est en moyenne constante. En intégrant (9) sur la boule et en moyennant dans le temps, $\Phi$ est l'opposé de la dérivée moyenne de cette énergie, donc nul, sauf si une source ou un puits d'énergie se trouve au centre. Or le centre de la cavité est un point ordinaire du gaz (le haut-parleur est sur la paroi) et le milieu est sans pertes. Donc $\Phi = 0$ :

$$\boxed{|a_+|=|a_-|}$$

### Q15
#### Solution
Quand $r\to0$, les termes les plus singuliers de $\underline v_\pm$ sont en $1/r^2$ (Q13) :

$$\underline v_+\sim\frac{i}{\rho_0\omega r^2}\,e^{-i\omega t}$$

$$\underline v_-\sim\frac{i}{\rho_0\omega r^2}\,e^{-i\omega t}$$

d'où le terme dominant de la vitesse :

$$\underline v_r\sim\frac{i\,(a_++a_-)}{\rho_0\,\omega\,r^2}\,e^{-i\omega t}$$

Il diverge en $r\to0$ et correspond à un débit volumique $4\pi r^2v_r$ non nul à travers une sphère infiniment petite, c'est-à-dire à une source ponctuelle au centre. Le champ physique doit rester fini (et la vitesse radiale est nulle au centre par symétrie) : ce terme doit s'annuler, ce qui impose

$$\boxed{a_+=-a_-}$$

C'est compatible avec $|a_+| = |a_-|$ (Q14). La pression devient $\underline p = 2ia_+\,\sin(kr)\,e^{-i\omega t}/r$, onde stationnaire régulière au centre.

### Q16
#### Solution
Sur la paroi rigide, la vitesse normale est nulle : $v_r(R_c,t) = 0$, donc d'après (4) $\partial p/\partial r = 0$ en $r = R_c$.

On pose $x = kr$ (sans dimension, avec $k = \omega/c$) et $f(x) = \sin x/x$. La pression est proportionnelle à $\sin(kr)/r$, qui vaut $k\,f(x)$, et

$$\frac{\partial}{\partial r}\left(\frac{\sin kr}{r}\right)=k^2f'(x)$$

La condition de résonance s'écrit donc

$$\boxed{f'(x)=0}$$

avec $x = \omega R_c/c$ et

$$\boxed{f(x)=\frac{\sin x}{x}}$$

soit $f'(x) = (x\cos x-\sin x)/x^2 = 0$.

### Q17
#### Solution
Les solutions sont les abscisses des extremums (tangentes horizontales) de $f(x) = \sin x/x$ pour $x>0$. Allure du graphe :

| $x$ | 0 | $\pi$ | 4,49 | $2\pi$ | 7,73 | $3\pi$ | 10,90 |
|---|---|---|---|---|---|---|---|
| $f(x)$ | 1 | 0 | −0,22 | 0 | 0,13 | 0 | −0,09 |

C'est une oscillation amortie en $1/x$, qui s'annule en chaque $n\pi$ ($n\geq1$) et dont les extremums valent $\pm1/\sqrt{1+x_n^2}$.

- **Existence** : $f$ est dérivable et s'annule en $n\pi$ et en $(n+1)\pi$ ; d'après le théorème de Rolle, $f'$ s'annule au moins une fois dans $]n\pi,(n+1)\pi[$.
- **Unicité** : la fonction $g(x) = x\cos x-\sin x$ a pour dérivée $g'(x) = -x\sin x$, de signe constant sur chaque intervalle $]n\pi,(n+1)\pi[$ ; elle y est strictement monotone et ne s'annule qu'une fois. Sur $]0,\pi]$, elle est strictement négative : la seule autre solution est $x = 0$, qui correspond à une pulsation nulle.

Il existe donc une infinité discrète de solutions $x_n$ ($n\geq1$), auxquelles correspondent les pulsations $\omega_n = c\,x_n/R_c$. Comme $g(n\pi) = (-1)^nn\pi$ et $g(n\pi+\pi/2) = -(-1)^n$ sont de signes opposés :

$$\boxed{x_n\in\left]n\pi,\ n\pi+\frac{\pi}{2}\right[}$$

(Rolle seul donne déjà $n\pi < x_n < (n+1)\pi$.) Par exemple, $x_1 = 4{,}493$ est bien compris entre $\pi$ et $3\pi/2$.

### Q18
#### Solution
Si $\cos x = 0$, alors $\sin x = \pm1$ et $x\cos x-\sin x = \mp1\neq0$ : aucune solution n'annule le cosinus. On peut donc diviser par $\cos x$ :

$$\boxed{\tan x=x}$$

Les solutions sont les intersections de la droite $y = x$ avec les branches de $y = \tan x$.

Sur chaque intervalle $]n\pi-\pi/2,\,n\pi+\pi/2[$, la fonction $h(x) = \tan x-x$ a pour dérivée $\tan^2x\geq0$ et parcourt tout $\mathbb R$ en croissant : il y a une seule intersection par branche, d'abscisse $x_n$.

Pour $n$ grand, la droite coupe la branche à une hauteur voisine de $n\pi$, très grande, donc tout près de l'asymptote verticale $x = n\pi+\pi/2$ :

$$\boxed{\lim_{n\to\infty}\left(x_n-n\pi\right)=\frac{\pi}{2}}$$

### Q19
#### Solution
On pose $x_n = n\pi+\pi/2-\delta_n$, avec $\delta_n\to0^+$. Comme $\tan(n\pi+\pi/2-\delta) = 1/\tan\delta$, l'équation devient

$$\tan\delta_n=\frac{1}{x_n}$$

Donc $\delta_n\sim1/x_n\sim1/(n\pi)$, plus précisément $\delta_n = 1/(n\pi)+O(1/n^2)$, et

$$x_n=n\pi+\frac{\pi}{2}-\frac{1}{n\pi}+o\left(\frac1n\right)$$

$$\boxed{\begin{aligned}
C_1 &= \pi\\
C_0 &= \frac{\pi}{2}\\
C_{-1} &= -\frac{1}{\pi}
\end{aligned}}$$

Vérification sur le tableau : pour $n = 8$, la formule donne $26{,}664$, contre $x_8 = 26{,}666$ ; l'écart est bien en $O(1/n^2)$.

### Q20
#### Solution
On cherche le zéro de $g(x) = x\cos x-\sin x$ (plutôt que de $\tan x-x$, qui a des pôles) sur $[n\pi,\,n\pi+\pi/2]$, où $g$ change de signe et ne s'annule qu'une fois (Q17).

**Dichotomie** : on coupe l'intervalle en deux, on garde la moitié aux bornes de laquelle $g$ change de signe, et on recommence jusqu'à ce que la largeur soit inférieure à la précision $\varepsilon$ voulue. Il faut $\log_2(\pi/(2\varepsilon))$ étapes, une quarantaine pour $\varepsilon = 10^{-12}$, et la convergence est garantie.

```python
from math import pi, sin, cos

def x_n(n, eps=1e-12):
    g = lambda x: x * cos(x) - sin(x)
    a, b = n * pi, n * pi + pi / 2      # g(a) et g(b) de signes opposés
    while b - a > eps:
        m = (a + b) / 2
        if g(a) * g(m) <= 0:
            b = m
        else:
            a = m
    return (a + b) / 2
```

Variantes plus rapides : la méthode de Newton ($x\leftarrow x-g(x)/g'(x)$ avec $g'(x) = -x\sin x$), initialisée par le développement de Q19, converge quadratiquement ; l'itération de point fixe $x\leftarrow n\pi+\arctan x$ converge aussi, car la dérivée de $\arctan$, $1/(1+x^2)$, est très petite devant 1.

## 4 — Cavité avec pertes

### Q21
#### Solution
On linéarise la conservation de la masse, $\partial\rho/\partial t+\rho_0\,\mathrm{div}\,\vec v = 0$ (à une dimension, c'est la relation $\rho-\rho_0 = -\rho_0\,\partial u/\partial x$ de Q2 dérivée par rapport au temps). On la dérive par rapport au temps et on utilise l'équation d'Euler (4) :

$$\begin{aligned}
\frac{\partial^2\rho}{\partial t^2} &= -\rho_0\,\mathrm{div}\,\frac{\partial\vec v}{\partial t}\\
&= \mathrm{div}\left(\overrightarrow{\mathrm{grad}}\,p\right)\\
&= \Delta p
\end{aligned}$$

L'équation d'état (10), avec $c$, $\tau_r$ et $\rho_0$ uniformes, donne $\Delta p = c^2\left(\Delta\rho+\tau_r\,\partial\Delta\rho/\partial t\right)$. D'où

$$\boxed{\Delta\rho+\tau_r\frac{\partial\Delta\rho}{\partial t}=\frac{1}{c^2}\frac{\partial^2\rho}{\partial t^2}}$$

### Q22
#### Solution
Avec $\underline\rho-\rho_0 = R_0e^{i(kx-\omega t)}$, l'opérateur $\Delta$ devient la multiplication par $-k^2$ et $\partial/\partial t$ la multiplication par $-i\omega$ :

$$-k^2+i\omega\tau_rk^2=-\frac{\omega^2}{c^2}$$

d'où

$$k^2=\frac{\omega^2}{c^2}\,\frac{1}{1-i\omega\tau_r}$$

Pour $\omega\tau_r\ll1$, $k^2\simeq(\omega^2/c^2)(1+i\omega\tau_r)$ et $\sqrt{1+i\omega\tau_r}\simeq1+i\omega\tau_r/2$ :

$$\boxed{k=\pm\frac{\omega}{c}\left(1+\frac{i\omega\tau_r}{2}\right)}$$

### Q23
#### Solution
Pour l'onde qui se propage vers les $x>0$, $k = k'+ik''$ avec $k' = \omega/c$ et $k'' = \omega^2\tau_r/(2c)>0$. À $t = 0$ et pour $R_0$ réel :

$$\rho(x,0)-\rho_0=R_0\,e^{-x/\delta}\cos\left(\frac{2\pi x}{\lambda}\right)$$

Le tracé est une sinusoïde dont l'enveloppe $\pm R_0e^{-x/\delta}$ décroît exponentiellement. Les deux échelles de longueur sont :

- la **longueur d'onde** $\lambda = 2\pi/k' = 2\pi c/\omega$, période spatiale des oscillations ;
- la **longueur d'atténuation** $\delta = 1/k'' = 2c/(\omega^2\tau_r)$, sur laquelle l'amplitude est divisée par $e$.

Leur rapport vaut $\delta/\lambda = 1/(\pi\omega\tau_r)\approx3$ pour $\omega\tau_r = 0{,}1$ :

| $x/\lambda$ | 0 | 1 | 2 | 3 | 5 | 10 |
|---|---|---|---|---|---|---|
| enveloppe $e^{-x/\delta}$ | 1 | 0,73 | 0,53 | 0,39 | 0,21 | 0,04 |

### Q24
#### Solution
À une dimension, la conservation de la masse $\partial\rho/\partial t+\rho_0\,\partial v/\partial x = 0$ donne $-i\omega R_0+ik\rho_0\underline V = 0$, soit $\underline V = \omega R_0/(\rho_0k)$. Au premier ordre, $\omega/k = c(1-i\omega\tau_r/2)$ :

$$\boxed{\underline v(x,t)=\frac{cR_0}{\rho_0}\left(1-\frac{i\omega\tau_r}{2}\right)e^{i(kx-\omega t)}}$$

L'équation d'état (10) donne directement

$$\boxed{\underline p(x,t)=c^2R_0\left(1-i\omega\tau_r\right)e^{i(kx-\omega t)}}$$

L'impédance vaut

$$\underline Z=\rho_0c\,\frac{1-i\omega\tau_r}{1-i\omega\tau_r/2}$$

soit, au premier ordre (en accord avec l'équation d'Euler, qui donne $\underline Z = \omega\rho_0/k$) :

$$\boxed{\underline Z\simeq\rho_0c\left(1-\frac{i\omega\tau_r}{2}\right)}$$

### Q25
#### Solution
Pour $a\ll1$, $\mathrm{Re}[(1-ia)e^{i\theta}] = \cos\theta+a\sin\theta\simeq\cos(\theta-a)$. À $t = 0$, avec $R_0$ réel :

$$p(x,0)\simeq c^2R_0\,e^{-x/\delta}\cos\left(k'x-\omega\tau_r\right)$$

$$v(x,0)\simeq\frac{cR_0}{\rho_0}\,e^{-x/\delta}\cos\left(k'x-\frac{\omega\tau_r}{2}\right)$$

Les deux courbes ont la même enveloppe décroissante et la même longueur d'onde, mais elles sont **décalées** : les maximums de $p$ sont décalés de $\Delta x = \omega\tau_r/(2k') = \lambda\,\omega\tau_r/(4\pi)$ vers les $x$ croissants par rapport à ceux de $v$, soit environ $\lambda/125$ pour $\omega\tau_r = 0{,}1$.

La partie imaginaire de $\underline Z$ se traduit par ce **déphasage** entre pression et vitesse : $\arg\underline Z = -\omega\tau_r/2$, donc en un point donné la pression est en avance de phase de $\omega\tau_r/2$ sur la vitesse. Les zéros et les maximums de $p$ et de $v$ ne coïncident plus, alors que pour une onde progressive sans pertes les deux courbes sont proportionnelles.

### Q26
#### Solution
Le modèle de pertes ne modifie que l'équation d'état : l'équation d'Euler (1) reste valable, et $\underline v = \frac{1}{i\omega\rho_0}\frac{\partial\underline p}{\partial x}$. La réflexion parfaite (paroi immobile) impose $v(L,t) = 0$, donc $\partial\underline p/\partial x = 0$ en $x = L$ :

$$ik\left(a_+e^{ikL}-a_-e^{-ikL}\right)=0$$

$$\boxed{a_-=a_+\,e^{2ikL}}$$

### Q27
#### Solution
En $x = 0$, l'onde qui part vers les $x>0$ est la somme de l'onde émise, d'amplitude $p_0$, et de l'onde $a_-$ réfléchie par la membrane, supposée parfaitement réfléchissante :

$$a_+=p_0+a_-$$

Avec $a_- = a_+e^{2ikL}$ (Q26) :

$$\boxed{a_+=\frac{p_0}{1-e^{2ikL}}}$$

C'est la somme des allers-retours successifs, $a_+ = p_0\sum_{q\geq0}e^{2iqkL}$.

### Q28
#### Solution
D'après l'équation d'Euler, $\underline v(0,t) = \frac{k}{\omega\rho_0}(a_+-a_-)e^{-i\omega t}$. En imposant $v(0,t) = v_0\cos\omega t$ et en utilisant Q26 :

$$a_+=\frac{\omega\rho_0}{k}\,\frac{v_0}{1-e^{2ikL}}$$

C'est le résultat de Q27 avec $p_0 = \omega\rho_0v_0/k\simeq\rho_0cv_0$. Au premier ordre en $\omega\tau_r$, $|\omega\rho_0/k|^2\simeq\rho_0^2c^2$. En écrivant $k = k'+ik''$ :

$$\boxed{|a_+|^2=\frac{\rho_0^2c^2\,v_0^2}{1-2e^{-2k''L}\cos(2k'L)+e^{-4k''L}}}$$

Le facteur $k''$ varie lentement avec $\omega$ ; le dénominateur est minimal quand $\cos(2k'L) = 1$, soit $k'L = n\pi$. Comme $k' = \omega/c$ exactement au premier ordre (12), les maximums d'intensité sont aux pulsations

$$\omega_n=\frac{n\pi c}{L}$$

les mêmes que pour la cavité sans pertes (Q8).

### Q29
#### Solution
D'après (12), $k'' = \omega^2\tau_r/(2c)$. Avec la définition de l'énoncé, $e^{-4k''L} = \eta$ et $e^{-2k''L} = \sqrt\eta$ : $\eta$ est l'atténuation de l'intensité sur un aller-retour, $\sqrt\eta$ celle de l'amplitude. Le dénominateur de Q28 s'écrit

$$D=\left(1-\sqrt\eta\right)^2+4\sqrt\eta\,\sin^2(k'L)$$

Près de $\omega_n$, $k'L = n\pi+(\omega-\omega_n)L/c$, donc $\sin^2(k'L)\simeq(\omega-\omega_n)^2L^2/c^2$ et

$$D\simeq\left(1-\sqrt\eta\right)^2\left[1+\left(\frac{\omega-\omega_n}{\Delta\omega}\right)^2\right]$$

avec $\Delta\omega = c(1-\sqrt\eta)/(2L\eta^{1/4})$. Pour $\eta$ proche de 1, $\eta^{1/4}\simeq1$ et $1-\sqrt\eta\simeq\omega^2\tau_rL/c$, donc $\Delta\omega\simeq\omega^2\tau_r/2$ :

$$\boxed{\frac{\Delta\omega}{\omega}=\frac{\omega\tau_r}{2}}$$

Comme $I\propto|a_+|^2$ :

$$\boxed{I=\frac{\alpha}{1+\left(\frac{\omega-\omega_n}{\Delta\omega}\right)^2}}$$

avec $\alpha\propto\rho_0^2c^2v_0^2/(1-\sqrt\eta)^2$, constante au voisinage de la résonance. $\Delta\omega$ est la demi-largeur à mi-hauteur du pic ; le facteur de qualité vaut $\omega_n/(2\Delta\omega) = 1/(\omega_n\tau_r)$.

### Q30
#### Solution
$\underline p(0,t) = (a_++a_-)e^{-i\omega t} = a_+(1+e^{2ikL})e^{-i\omega t}$. Avec Q28 et $e^{2ikL} = \sqrt\eta\,e^{i\theta}$, où $\theta = 2(\omega-\omega_n)L/c$ est petit près de la résonance :

$$\underline p(0,t)=\rho_0cv_0\,\frac{1+\sqrt\eta\,e^{i\theta}}{1-\sqrt\eta\,e^{i\theta}}\,e^{-i\omega t}$$

Au premier ordre, le numérateur vaut 2 et le dénominateur $(1-\sqrt\eta)-i\theta$. Comme $\theta/(1-\sqrt\eta) = (\omega-\omega_n)/\Delta\omega$ (Q29) :

$$\underline p(0,t)\simeq\frac{2\rho_0cv_0}{1-\sqrt\eta}\;\frac{e^{-i\omega t}}{1-i\,(\omega-\omega_n)/\Delta\omega}$$

L'amplitude complexe a pour argument $\psi = \arctan[(\omega-\omega_n)/\Delta\omega]$, donc $p(0,t) = |\underline P|\cos(\omega t-\psi)$. Par rapport à la vitesse imposée $v_0\cos\omega t$, la phase de la pression vaut

$$\boxed{\varphi_p=-\arctan\left(\frac{\omega-\omega_n}{\Delta\omega}\right)}$$

Elle tend vers $+\pi/2$ en dessous de la résonance, vaut 0 à la résonance (pression en phase avec la vitesse, impédance d'entrée réelle, puissance fournie maximale) et tend vers $-\pi/2$ au-dessus.

Elle vaut $\mp\pi/4$ en $\omega_n\pm\Delta\omega$ : la rotation de phase de $\pi$ se fait sur une largeur de l'ordre de $2\Delta\omega$.

Le facteur $\omega\rho_0/k$ n'ajoute à cette phase qu'un terme constant $+\omega\tau_r/2$, l'avance de la pression sur la vitesse vue en Q25 ; il est négligeable.

## 5 — Dispositif expérimental

### Q31
#### Solution
La résonance $n$ correspond à $\omega_nR_c/c = x_n$, donc $c = \omega_nR_c/x_n$. Avec $k_B = mc^2/(\gamma T_0)$ (Q6) et $\gamma = 5/3$ :

$$\boxed{k_B=\frac{3\,m\,\omega_n^2R_c^2}{5\,T_0\,x_n^2}}$$

$x_n$ est un nombre mathématique, calculable avec une précision arbitraire. En différentiant le logarithme :

$$\frac{\delta k_B}{k_B}=2\,\frac{\delta\omega_n}{\omega_n}+2\,\frac{\delta R_c}{R_c}+\frac{\delta T_0}{T_0}$$

Pour $\delta k_B/k_B<10^{-6}$, chaque paramètre pris seul doit vérifier :

- $\delta\omega_n/\omega_n<5\times10^{-7}$, soit 5 mHz sur 10 kHz ;
- $\delta R_c/R_c<5\times10^{-7}$, soit $\delta R_c<25$ nm pour $R_c = 5$ cm ;
- $\delta T_0/T_0<10^{-6}$, soit $\delta T_0<3\times10^{-4}$ K (0,3 mK) à 273 K.

La masse $m$ doit aussi être connue à mieux que $10^{-6}$ près (Q66).

## 5.1 — Contrôle de la température

### Q32
#### Solution
Pour un fil cylindrique homogène de section $\pi D^2/4$ :

$$\boxed{R=\frac{4\,\rho_{el}\,L}{\pi D^2}}$$

Pour $R = 25\ \Omega$, avec $\rho_{el} = 1{,}06\times10^{-7}\ \Omega\,\mathrm m$ et $D = 80\ \mu\mathrm m$ :

$$\begin{aligned}
L &= \frac{\pi D^2R}{4\rho_{el}}\\
&= \frac{\pi\times6{,}4\times10^{-9}\times25}{4{,}24\times10^{-7}}\ \mathrm m\\
&\approx 1\ \mathrm m
\end{aligned}$$

(1,2 m). Ce fil, bien plus long que la sonde (6 cm), est enroulé sur son support (figure 3).

### Q33
#### Solution
$R_T = \rho_{el}L/S$. En négligeant la dilatation du fil (de l'ordre de $10^{-5}\ \mathrm{K^{-1}}$, contre $\alpha\approx4\times10^{-3}\ \mathrm{K^{-1}}$) :

$$\frac{\mathrm dR_T}{R_T}=\alpha\,\mathrm dT$$

Pour $\mathrm dT = 100\ \mu\mathrm K$ :

$$\begin{aligned}
\frac{\delta R_T}{R_T} &= 3{,}92\times10^{-3}\times10^{-4}\\
&\approx 4\times10^{-7}
\end{aligned}$$

Pour $R_T\approx25\ \Omega$, il faut donc résoudre $\delta R_T\approx1\times10^{-5}\ \Omega$ (10 µΩ).

### Q34
#### Solution
273,16 K est la température du **point triple de l'eau**, où la glace, l'eau liquide et la vapeur coexistent à l'équilibre (sous environ 611 Pa). Jusqu'en 2019, cette température définissait le kelvin ; depuis que $k_B$ est fixée, elle est mesurée (273,16 K à environ 0,1 mK près).

### Q35
#### Solution
La sonde est étalonnée au point triple, où sa résistance $R_{tp}$ est connue. Au premier ordre, on en déduit la température par

$$T=T_{tp}+\frac{R_T-R_{tp}}{\alpha\,R_{tp}}$$

Une erreur relative $\delta\alpha/\alpha$ sur $\alpha$ produit l'erreur

$$\delta T=\left|T-T_{tp}\right|\frac{\delta\alpha}{\alpha}$$

Avec $\delta\alpha/\alpha = 10^{-2}$ et $\delta T<10^{-4}$ K :

$$\boxed{\left|T-273{,}16\ \mathrm K\right|<10\ \mathrm{mK}}$$

Il faut travailler au voisinage immédiat du point triple : c'est pourquoi le bain est régulé vers 273,16 K.

### Q36
#### Solution
- Le platine est un métal **noble** : inoxydable et chimiquement inerte, il garde une relation $R(T)$ stable et reproductible dans le temps et après des cycles thermiques. On l'obtient très pur, il est ductile (fils fins) et fond à 1768 °C (large domaine d'emploi).
- Sa **résistivité est élevée**, 4 à 7 fois celle de l'or, du cuivre ou de l'argent : 25 Ω tiennent dans environ 1 m de fil au lieu de 5 à 8 m, d'où une sonde compacte, avec un coefficient $\alpha$ comparable.
- L'étain, de résistivité et de coefficient voisins, est mou, s'oxyde, fond à 232 °C et subit sous 13 °C une transition allotropique (étain blanc en étain gris) : il ne peut pas servir d'étalon.

### Q37
#### Solution
Le voltmètre étant d'impédance infinie, le courant secondaire est nul. Pour un transformateur parfait, le courant primaire est proportionnel au courant secondaire (rapport $m$) : il est donc nul lui aussi, alors que la tension primaire ne l'est pas. L'impédance du primaire est **infinie** : le transformateur ne prélève aucun courant sur le diviseur $R_S$–$R_T$. Pour un transformateur réel, elle se réduit à celle de l'inductance magnétisante, très grande devant $R_S$.

### Q38
#### Solution
Aucun courant ne traverse le transformateur ni le voltmètre : $R_S$ et $R_T$ sont en série, parcourues par $\underline I = \underline U_E/(R_S+R_T)$. On prend le bas de $R_T$ comme origine des potentiels. D'après le schéma :

- le point milieu M, entre $R_S$ et $R_T$, est au potentiel $R_T\underline I$ ;
- le primaire est aux bornes de $R_S$ : $\underline U_1 = R_S\underline I$, et le secondaire délivre $\underline U_2 = m\underline U_1$ ;
- le secondaire est branché entre le bas de $R_T$ et une borne du voltmètre, dont l'autre borne est reliée à M.

Avec les enroulements orientés comme sur le schéma (les deux tensions se retranchent, ce qui rend l'équilibre possible), la loi des mailles donne

$$\boxed{\underline U_S=\frac{mR_S-R_T}{R_S+R_T}\,\underline U_E}$$

### Q39
#### Solution
$\underline U_S = 0$ pour

$$\boxed{R_T=m\,R_S}$$

### Q40
#### Solution
C'est une **méthode de zéro** :

- à l'équilibre, $R_T = mR_S$ ne dépend ni de l'amplitude ni de la stabilité de $U_E$, ni de l'étalonnage, du gain ou de la linéarité du voltmètre, qui sert seulement de détecteur de zéro : il doit être sensible, pas exact ;
- la précision repose sur la résistance étalon $R_S$ et sur $m$, rapport de nombres de spires réglable à $10^{-6}$ près et très stable, car géométrique ;
- avec un rapport fixe, $R_T$ se déduirait du rapport $U_S/U_E$, à connaître à $2\times10^{-7}$ près pour résoudre 100 µK (Q33) : l'étalonnage et la linéarité du voltmètre, comme toute dérive de la source, se reporteraient sur $R_T$.

### Q41
#### Solution
Avec $R_S\approx R_T\approx25\ \Omega$, on a $m\approx1$. Si $R_S$ est connue exactement :

$$\frac{\delta R_T}{R_T}=\frac{\delta m}{m}$$

et l'incertitude sur la température vaut

$$\begin{aligned}
\delta T &= \frac{1}{\alpha}\,\frac{\delta m}{m}\\
&= \frac{10^{-7}}{3{,}92\times10^{-3}}\ \mathrm K\\
&\approx 3\times10^{-5}\ \mathrm K
\end{aligned}$$

soit environ 30 µK, en dessous de l'objectif de 100 µK.

### Q42
#### Solution
- **Forces électromotrices thermoélectriques** : aux jonctions de métaux différents (platine, cuivre, connecteurs) à des températures légèrement différentes, l'effet Seebeck crée des tensions continues de l'ordre du µV. Le déséquilibre à détecter vaut $U_E\,\delta R/(2R)\approx2\times10^{-7}\,U_E$ pour $\delta R/R = 4\times10^{-7}$ : en continu, ces tensions parasites le masqueraient. En alternatif, elles sont éliminées.
- **Dérives et bruit basse fréquence** : les tensions de décalage des amplificateurs et le bruit en $1/f$ sont rejetés en travaillant à une fréquence choisie, avec une détection synchrone.
- **Rapport de transformateur** : seul l'alternatif permet d'utiliser un transformateur, dont le rapport, fixé par des nombres de spires, est bien plus exact et stable qu'un rapport de résistances ajustables (boîte à décades), sensibles à la température et au vieillissement.

## 5.2 — Mesure du rayon de la cavité

### Q43
#### Solution
Le résonateur, en cuivre, est aussi une **cavité électromagnétique**. On y injecte des micro-ondes par une petite antenne et on détecte avec une seconde antenne les fréquences de résonance des modes électromagnétiques. Pour une sphère conductrice, elles valent $f = z\,c_0/(2\pi nR_c)$ : $z$ est une racine connue (fonction de Bessel sphérique ou sa dérivée ; $z\approx2{,}74$ pour le premier mode TM), $c_0$ la célérité de la lumière dans le vide et $n$ l'indice du gaz.

Ordres de grandeur : la longueur d'onde est de l'ordre du rayon, d'où

$$f\approx\frac{2{,}7\times3\times10^{8}}{2\pi\times0{,}05}\ \mathrm{Hz}$$

soit quelques GHz (environ 3 GHz). Une fréquence micro-onde se mesure avec une exactitude relative bien meilleure que $10^{-7}$ ; la largeur des résonances (pertes par effet de peau dans le cuivre) et les défauts de forme de la cavité limitent la précision sur $R_c$, et une précision relative de quelques $10^{-7}$ (une dizaine de nanomètres) est l'objectif (Q31). Il faut corriger de l'indice de l'argon ($n-1\approx3\times10^{-4}$ sous 1 bar) ou mesurer sous vide. Mesurés dans la même cavité, à la même température et à la même pression, les modes acoustiques et électromagnétiques donnent directement le rapport $c/c_0$, sans même connaître $R_c$.

## 5.3 — Mesure des résonances acoustiques de la cavité

**Fonctionnement en haut-parleur.** Données utiles : $S = \pi r^2\approx4{,}1\times10^{-5}\ \mathrm{m^2}$, $M = M_SS\approx1{,}8\times10^{-6}$ kg et $\kappa = M\omega_0^2\approx1{,}8\times10^5\ \mathrm{N\,m^{-1}}$.

### Q44
#### Solution
Le ressort est au repos pour $d = 0$ ($D = D_r$). Avec $C = \varepsilon S/D$ et $D = D_r+d$ :

$$\boxed{E_p=\frac12\kappa d^2+\frac12\,\frac{\varepsilon S}{D_r+d}\,U^2}$$

ou, en fonction de la charge $Q = CU$ de l'armature :

$$E_p=\frac12\kappa d^2+\frac{Q^2\left(D_r+d\right)}{2\varepsilon S}$$

### Q45
#### Solution
À charge fixée (système isolé), la force électrique sur la membrane, projetée sur l'axe des $D$ croissants, dérive de l'énergie électrique :

$$\begin{aligned}
F_e &= -\frac{\partial}{\partial D}\left(\frac{Q^2D}{2\varepsilon S}\right)_Q\\
&= -\frac{Q^2}{2\varepsilon S}
\end{aligned}$$

soit, avec $Q = \varepsilon SU/D$ :

$$\boxed{F_e=-\frac{\varepsilon S\,U^2}{2D^2}}$$

À tension fixée, on retrouve le même résultat avec $F_e = +\partial(CU^2/2)/\partial D$, le signe changeant parce que le générateur fournit du travail. La force est **attractive** : elle rapproche la membrane de la plaque arrière, quel que soit le signe de $U$.

### Q46
#### Solution
À l'équilibre, $-\kappa d+F_e = 0$. Sous la tension de polarisation, la flèche statique vérifie $\kappa d_0 = -\varepsilon SU_0^2/(2D_0^2)$.

On pose $U = U_0+u$ et $D = D_0+x$, puis on linéarise au premier ordre en $u$ et $x$ :

$$-\kappa x-\frac{\varepsilon SU_0}{D_0^2}\,u+\frac{\varepsilon SU_0^2}{D_0^3}\,x=0$$

soit, avec $C_0 = \varepsilon S/D_0$ :

$$x=-\frac{C_0U_0/D_0}{\kappa-C_0U_0^2/D_0^2}\,u$$

Numériquement, $C_0U_0^2/D_0^2\approx3\times10^2\ \mathrm{N\,m^{-1}}$ est négligeable devant $\kappa\approx1{,}8\times10^5\ \mathrm{N\,m^{-1}}$ :

$$\boxed{x(t)\simeq-\frac{C_0U_0}{\kappa D_0}\,u(t)}$$

Ce régime quasi statique suppose l'inertie négligeable, $M\omega^2\ll\kappa$, soit

$$\boxed{\omega\ll\omega_0}$$

L'excitation doit être de fréquence très inférieure à la résonance mécanique de la membrane (50 kHz). La flèche statique $d_0 = -C_0U_0^2/(2\kappa D_0)\approx-15$ nm est bien négligeable devant $D_r$.

### Q47
#### Solution
Pour $f = 4$ kHz, très inférieure à 50 kHz, Q46 s'applique :

$$\begin{aligned}
|x| &= \frac{C_0U_0\,|u|}{\kappa D_0}\\
&= \frac{6{,}1\times10^{-12}\times130\times1}{1{,}8\times10^{5}\times2\times10^{-5}}\ \mathrm m\\
&\approx 2\times10^{-10}\ \mathrm m
\end{aligned}$$

$$\begin{aligned}
|v| &= 2\pi f\,|x|\\
&\approx 6\times10^{-6}\ \mathrm{m\,s^{-1}}
\end{aligned}$$

Le déplacement est inférieur au nanomètre. Avec la capacité d'un condensateur plan couvrant toute la membrane, $\varepsilon_0\pi r^2/D_r\approx18$ pF, on trouverait trois fois plus : la capacité réelle $C_0$ est plus faible, l'électrode arrière ne couvrant pas toute la membrane. L'ordre de grandeur, $10^{-10}$ à $10^{-9}$ m, n'en dépend pas.

### Q48
#### Solution
- La force électrique est **quadratique** en tension. Sans polarisation, $u = u_m\cos\omega t$ donnerait une force proportionnelle à $u_m^2\cos^2\omega t = \frac{u_m^2}{2}(1+\cos2\omega t)$ : la membrane vibrerait à $2\omega$, avec une amplitude en $u_m^2$, et le transducteur ne serait pas linéaire.
- Avec $U_0\gg|u|$, la partie variable de la force vaut $-\varepsilon SU_0u/D_0^2$ : elle est **linéaire** en $u$, à la pulsation d'excitation. Elle dépasse le terme quadratique d'un facteur $4U_0/u_m$, environ 500 pour une amplitude de 1 V.
- En microphone, le signal $u = U_0x/D_0$ (Q50) est proportionnel à $U_0$ : sans polarisation, pas de charge, donc pas de signal au premier ordre.

### Q49
#### Solution
- **Claquage** : le champ dans l'entrefer vaut déjà $U_0/D_0\approx7\times10^6\ \mathrm{V\,m^{-1}}$, plus que le champ disruptif de l'air en grand intervalle (environ $3\times10^6\ \mathrm{V\,m^{-1}}$). Seul le très faible écartement évite la décharge (loi de Paschen) ; la marge est faible, d'autant que les gaz rares comme l'argon claquent plus facilement que l'air.
- **Stabilité et linéarité** : la flèche statique $d_0\propto U_0^2$ et la raideur électrostatique négative $C_0U_0^2/D_0^2$ croissent avec $U_0$. À tension trop élevée, la membrane serait attirée jusqu'au contact de la plaque arrière (instabilité, vers 2 kV avec ces données), et la réponse cesserait d'être linéaire bien avant.

**Principe du microphone.**

### Q50
#### Solution
Débranché, le condensateur garde sa charge $Q = C_0U_0$. Comme $U = Q/C = QD/(\varepsilon S)$ :

$$U_0+u=\frac{Q\left(D_0+x\right)}{\varepsilon S}$$

et, avec $Q/(\varepsilon S) = U_0/D_0$ :

$$\boxed{u(t)=\frac{U_0}{D_0}\,x(t)}$$

Le gain vaut $U_0/D_0 = 6{,}5\times10^6\ \mathrm{V\,m^{-1}}$. À charge constante, la relation est exactement linéaire en $x$ et ne dépend pas de l'aire effective des électrodes.

### Q51
#### Solution
On note A la borne haute du microphone, de potentiel $U_0+u_A$, et on travaille en amplitudes complexes (dérivation : multiplication par $-i\omega$). La source $U_0$ est une masse pour les variations. La valeur $C_1 = 12$ pF est lue sur le schéma. La charge du microphone vaut $q = C(U_0+u_A)$ avec $C\simeq C_0(1-x/D_0)$, soit au premier ordre :

$$\underline q=C_0\left(\underline u_A-\frac{U_0}{D_0}\,\underline x\right)$$

Le microphone équivaut donc à une source de tension $(U_0/D_0)\underline x$ en série avec $C_0$. Loi des nœuds en A (courants sortant vers $R_1$, vers le microphone et vers $C_1$) :

$$\frac{\underline u_A}{R_1}-i\omega C_0\left(\underline u_A-\frac{U_0}{D_0}\,\underline x\right)-i\omega C_1\left(\underline u_A-\underline U_i\right)=0$$

Au nœud d'entrée de l'amplificateur :

$$-i\omega C_1\left(\underline u_A-\underline U_i\right)=\frac{\underline U_i}{R_2}$$

En éliminant $\underline u_A$ :

$$\boxed{\underline U_i=\frac{U_0}{D_0}\;\frac{\underline x}{1-\dfrac{1}{\omega^2R_1R_2C_0C_1}+\dfrac{i}{\omega}\left(\dfrac{1}{R_1C_0}+\dfrac{1}{R_2C_0}+\dfrac{1}{R_2C_1}\right)}}$$

C'est un filtre passe-haut du second ordre appliqué à $(U_0/D_0)\underline x$.

### Q52
#### Solution
Valeurs numériques :

| grandeur | valeur |
|---|---|
| $1/(R_1C_0)$ | $1{,}6\times10^2\ \mathrm{s^{-1}}$ |
| $1/(R_2C_0)$ | $1{,}6\times10^3\ \mathrm{s^{-1}}$ |
| $1/(R_2C_1)$ | $8\times10^2\ \mathrm{s^{-1}}$ |
| somme des trois | $2{,}6\times10^3\ \mathrm{s^{-1}}$ |
| $1/(R_1R_2C_0C_1)$ | $1{,}4\times10^5\ \mathrm{s^{-2}}$ |

Les résonances étudiées vont de $f_1\approx4{,}4$ kHz (pour $x_1 = 4{,}49$, $c\approx308$ m/s et $R_c = 5$ cm) à environ 30 kHz pour le dixième mode ; la figure 5 montre un pic vers 10,7 kHz.

Dès $f = 4$ kHz, soit $\omega\approx2{,}5\times10^4\ \mathrm{s^{-1}}$, le terme imaginaire du dénominateur vaut 0,1 et le terme réel correctif $2\times10^{-4}$ : le module vaut 0,995 et le déphasage 6°. Sur toute la gamme utilisée :

$$\underline U_i\simeq\frac{U_0}{D_0}\,\underline x$$

ce qui est le gain de Q50, à moins de 1 % près. Physiquement, pour $\omega\gg1/(R_1C_0)$ la charge n'a pas le temps de s'écouler par $R_1$ (fonctionnement à charge constante), et pour $\omega\gg1/(R_2C_1)$ la liaison capacitive transmet la tension sans atténuation. La fréquence de coupure de l'ensemble est d'environ 0,4 kHz.

### Q53
#### Solution
La surpression $p$ exerce sur la membrane la force $pS$, dirigée vers la plaque arrière ($D$ diminue). À charge constante, la force électrique $-Q^2/(2\varepsilon S)$ ne dépend pas de $x$ : elle n'intervient pas au premier ordre. Le principe fondamental de la dynamique s'écrit $M\ddot x = -\kappa x-pS$, soit en régime sinusoïdal :

$$\left(\kappa-M\omega^2\right)\underline x=-\underline p\,S$$

$$\boxed{\underline x=-\frac{\underline p}{M_S\left(\omega_0^2-\omega^2\right)}}$$

Pour $\omega\ll\omega_0$, $\underline x\simeq-\underline p/(M_S\omega_0^2)$.

### Q54
#### Solution
D'après Q52 et Q53, pour $\omega\ll\omega_0$ :

$$\underline U_i=-\frac{U_0}{D_0M_S\omega_0^2}\,\underline p$$

La sensibilité en pression du microphone vaut

$$\boxed{s=\frac{U_0}{D_0\,M_S\,\omega_0^2}}$$

$$\begin{aligned}
s &= \frac{130}{2\times10^{-5}\times0{,}044\times\left(2\pi\times5\times10^{4}\right)^2}\ \mathrm{V\,Pa^{-1}}\\
&\approx 1{,}5\times10^{-3}\ \mathrm{V\,Pa^{-1}}
\end{aligned}$$

soit environ 2 mV/Pa à l'entrée de l'amplificateur (30 mV/Pa en sortie, après le gain 20). C'est le même ordre de grandeur que la donnée du constructeur, 4,3 mV/Pa : le modèle d'un piston rigide sur un ressort décrit grossièrement une membrane tendue qui se déforme.

**Phase du signal.**

### Q55
#### Solution
D'après (17), $V(t) = X\cos\omega t-Y\sin\omega t$.

- **Circuit 1 : multiplieur** (mélangeur). Il forme le produit du signal par la référence, $\cos\omega t$ ou $\sin\omega t$, fournie par le générateur qui pilote l'excitation (même fréquence, phase connue) :

$$V(t)\cos\omega t=\frac{X}{2}+\frac{X}{2}\cos2\omega t-\frac{Y}{2}\sin2\omega t$$

- **Circuit 2 : filtre passe-bas** (moyenneur) de constante de temps $\tau_f\gg1/\omega$. Il ne garde que la composante continue :

$$\langle V(t)\cos\omega t\rangle=\frac{X}{2}$$

De même, $\langle V(t)\sin\omega t\rangle = -Y/2$. La sortie donne $X$ ou $Y$ selon la référence choisie. Seules les composantes du signal comprises dans une bande de largeur de l'ordre de $1/\tau_f$ autour de $\omega$ contribuent : le bruit large bande, les tensions continues et les signaux à d'autres fréquences sont rejetés, ce qui permet d'extraire un signal faible noyé dans le bruit.

### Q56
#### Solution
Les deux microphones sont montés sur la sphère : l'émetteur, utilisé en haut-parleur, et le récepteur. Branchements :

```text
B  sortie U (continue, U0)     ---> E  entrée « U (continue) »
B  sortie U (continue, U0)     ---> D  entrée « U0 »
C  sortie cos(ωt)              ---> E  entrée « u(t) (alternative) »
E  sortie « U + u(t) »         ---> microphone émetteur (haut-parleur)
microphone récepteur           ---> D  « Entrée »
D  « Sortie »                  ---> A  « Signal »
C  sortie cos(ωt), puis sin(ωt) ---> A  « Référence »
A  « Sortie »                  ---> voltmètre ou acquisition (X, puis Y)
```

L'alimentation B polarise les deux microphones : l'émetteur par le T de polarisation E, le récepteur par l'amplificateur D, qui contient $R_1$. La référence de la détection synchrone vient du **même** générateur que l'excitation, ce qui assure la synchronisation en fréquence et en phase. Avec une détection synchrone simple, on mesure $X$ avec la référence $\cos\omega t$, puis $Y$ avec la référence $\sin\omega t$ (commutation entre les deux sorties de C ; deux détections en parallèle donneraient les deux quadratures à la fois).

### Q57
#### Solution
On identifie $X+iY$ à l'amplitude complexe du signal, proportionnelle à (16) par un facteur réel (sensibilités des transducteurs) ; on note $V_0$ le produit de ce facteur par $p_0$. Avec $e^{i\varphi}\simeq1+i\varphi$, $\eta = 1-\epsilon$, et en négligeant le terme du second ordre $\epsilon\varphi$ :

$$1-\eta\,e^{i\varphi}\simeq\epsilon-i\varphi$$

d'où

$$X+iY=\frac{V_0}{\epsilon-i\varphi}$$

$$\boxed{X=\frac{V_0\,\epsilon}{\epsilon^2+\varphi^2}}$$

$$\boxed{Y=\frac{V_0\,\varphi}{\epsilon^2+\varphi^2}}$$

avec $\varphi = 2(\omega-\omega_n)R_c/c$. En posant $\Delta\omega = \epsilon c/(2R_c)$ et $\xi = (\omega-\omega_n)/\Delta\omega$, on obtient $X = (V_0/\epsilon)/(1+\xi^2)$ et $Y = (V_0/\epsilon)\,\xi/(1+\xi^2)$.

Remarque : (16) vient de la partie 4, écrite avec $e^{-i\omega t}$, alors que (17) utilise $e^{+i\omega t}$. En toute rigueur, l'amplitude de (17) est la conjuguée de celle de (16) : seul le signe de $Y$ change.

### Q58
#### Solution
$X$ est une **courbe d'absorption** (lorentzienne) et $Y$ une **courbe de dispersion** :

| $(\omega-\omega_n)/\Delta\omega$ | −3 | −1 | 0 | 1 | 3 |
|---|---|---|---|---|---|
| $X/(V_0/\epsilon)$ | 0,1 | 0,5 | 1 | 0,5 | 0,1 |
| $Y/(V_0/\epsilon)$ | −0,3 | −0,5 | 0 | 0,5 | 0,3 |

- $X$ est paire en $\omega-\omega_n$, maximale à la résonance ($V_0/\epsilon$), de demi-largeur à mi-hauteur $\Delta\omega = \epsilon c/(2R_c)$.
- $Y$ est impaire, nulle à la résonance où sa pente est maximale, extrémale ($\pm V_0/(2\epsilon)$) en $\omega_n\pm\Delta\omega$, et décroît en $1/(\omega-\omega_n)$ loin de la résonance.

Dans le plan $(X,Y)$, le point décrit le cercle de centre $(V_0/(2\epsilon),0)$ qui passe par l'origine, parcouru une fois quand $\omega$ traverse la résonance.

### Q59
#### Solution
- L'amplitude $\sqrt{X^2+Y^2}$, proportionnelle à $1/\sqrt{1+\xi^2}$, a une **tangente horizontale** au sommet : un écart de fréquence ne la modifie qu'au second ordre. Le maximum est mal défini en présence de bruit ou de dérive de l'amplitude (source, gain, température).
- La quadrature $Y$ s'annule à la résonance avec une **pente maximale** : son passage par zéro repère $\omega_n$ au premier ordre, et un zéro ne dépend ni de l'amplitude du signal ni du gain de la chaîne.
- La détection synchrone ne retient que la composante à la fréquence d'excitation, dans une bande étroite : le rapport signal sur bruit est bien meilleur qu'avec un voltmètre large bande.
- Mesurer $X$ et $Y$ permet d'ajuster le modèle complet de la résonance (cercle, Q60–Q62) à l'ensemble des points, ce qui donne $\omega_n$ et la largeur avec une incertitude très inférieure à la largeur du pic.

### Q60
#### Solution
Une rotation d'angle $\theta_0$ autour de 0 revient à multiplier l'amplitude complexe par $e^{i\theta_0}$ : le signal mesuré présente, par rapport à la référence, un **déphasage supplémentaire constant** $\theta_0$ que le modèle (16) ne contient pas. Sur la figure 5, le centre du cercle est vers $(-1{,}45\,;\,-2{,}4)$ au lieu d'être sur l'axe réel positif, ce qui correspond à $\theta_0\approx-120°$ (à $2\pi$ près).

Explication plausible : la chaîne d'excitation et de détection introduit des déphasages, constants sur la largeur du pic (environ 1 Hz) :

- le générateur impose la **tension** de l'émetteur, donc son **déplacement** (Q46), alors que (16) est écrite pour la **vitesse** de la paroi, en quadrature avec le déplacement : rotation de $\pm90°$ ;
- les transductions changent de signe (déplacement opposé à $u$ en Q46, tension opposée à $p$ en Q54) ;
- les filtres de l'électronique (passe-haut de Q51, quelques degrés), les câbles et la détection synchrone ajoutent leurs propres déphasages.

Un fond complexe dû aux autres modes ou à un couplage électrique direct translaterait le cercle au lieu de le faire tourner ; l'énoncé indique que l'effet principal est la rotation.

### Q61
#### Solution
**Méthode.** Dans le modèle, la résonance ($\varphi = 0$) correspond au point du cercle le plus éloigné de l'origine, diamétralement opposé au point le plus proche de 0 (le cercle passe presque par l'origine, car $\eta\simeq1$). Une rotation autour de 0 conserve cette propriété. On trace la droite qui passe par l'origine et par le centre du cercle : elle recoupe le cercle au point de résonance, où l'amplitude $\sqrt{X^2+Y^2}$ est maximale. On lit ses coordonnées, puis on cherche sur la figure de gauche la fréquence où $X$ et $Y$ prennent simultanément ces valeurs.

**Lecture.** Le centre est vers $\Omega\approx(-1{,}45\,;\,-2{,}4)$ et le rayon vaut environ 2,8 : l'origine est pratiquement sur le cercle, et le point de résonance est vers $2\Omega\approx(-2{,}9\,;\,-4{,}8)$. Sur la figure de gauche, $X\approx-2{,}9$ et $Y\approx-4{,}8$ simultanément vers 10 701,8 Hz :

$$\boxed{f_3\approx10\,701{,}8\ \mathrm{Hz}}$$

à environ 0,1 Hz près (lecture graphique). Contrôle : avec $c\approx307{,}8$ m/s (argon à 273,16 K) et $x_3 = 10{,}904$, $R_c = c\,x_3/(2\pi f_3)\approx4{,}99$ cm, en accord avec le rayon annoncé : le pic est bien le troisième mode radial.

### Q62
#### Solution
**Méthode.** Dans le modèle $X+iY = V_0/(\epsilon-i\varphi)$, l'angle sous lequel on voit un point du cercle depuis son centre, compté à partir du point de résonance, vaut $2\arctan[(\omega-\omega_n)/\Delta\omega]$.

Les points de mi-hauteur de l'intensité, $\omega = \omega_n\pm\Delta\omega$, sont donc à 90° de part et d'autre du point de résonance : ce sont les extrémités du diamètre perpendiculaire à la droite qui joint l'origine au centre. On trace ce diamètre, on lit les deux points et leurs fréquences $f_-$ et $f_+$ sur la figure de gauche ; la largeur totale à mi-hauteur vaut $f_+-f_-$.

**Lecture.** Les deux points sont vers $(-3{,}8\,;\,-1{,}0)$ et $(0{,}9\,;\,-3{,}8)$, atteints vers $f_-\approx10\,701{,}1$ Hz et $f_+\approx10\,702{,}4$ Hz :

$$\boxed{f_+-f_-\approx1{,}3\ \mathrm{Hz}}$$

soit une demi-largeur $\Delta f\approx0{,}6$ Hz (à 0,2 Hz près) et un facteur de qualité $f_3/(f_+-f_-)\approx8\times10^3$. Les extremums de $X$, vers 10 701,4 Hz et 10 702,9 Hz, confirment cette valeur : ce sont les points du cercle situés à $-59°$ et $+121°$ de la résonance vus du centre, et leur écart en fréquence vaut $(\tan29{,}5°+\tan60{,}5°)\,\Delta f\approx2{,}3\,\Delta f$, soit 1,5 Hz.

## 6.1 — Effets systématiques : pureté du gaz

### Q63
#### Solution
Un mélange de gaz parfaits est un gaz parfait : $PV = (n_1+n_2)RT$. Son énergie interne et son enthalpie sont les sommes de celles des constituants, donc ses capacités thermiques molaires sont

$$\bar C_{V,mix}=\sum_ix_i\bar C_{V,i}$$

$$\bar C_{P,mix}=\sum_ix_i\bar C_{P,i}$$

et elles vérifient la relation de Mayer $\bar C_{P,mix}-\bar C_{V,mix} = R$. Le raisonnement de la loi de Laplace s'applique avec $\gamma_{mix} = \bar C_{P,mix}/\bar C_{V,mix}$. On en déduit $\chi_S = 1/(\gamma_{mix}P)$, puis $c^2 = \gamma_{mix}P/\rho$.

Avec $N$ molécules dans $V$, $\rho = Nm_{mix}/V$, où $m_{mix} = \sum_ix_im_i$ est la masse moyenne d'une molécule, et $P = Nk_BT/V$. Donc $P/\rho = k_BT/m_{mix}$ :

$$\boxed{c^2=\frac{\gamma_{mix}\,k_BT}{m_{mix}}}$$

### Q64
#### Solution
D'après (18), $\bar C_{V,i} = R/(\gamma_i-1)$ et $\bar C_{P,i}-\bar C_{V,i} = R$. Donc $\gamma_{mix}-1 = R/\bar C_{V,mix}$, soit

$$\frac{1}{\gamma_{mix}-1}=\frac{1-\epsilon}{\gamma_1-1}+\frac{\epsilon}{\gamma_2-1}$$

Au premier ordre en $\epsilon$ :

$$\boxed{\gamma_{mix}=\gamma_1+\epsilon\,\frac{(\gamma_1-1)(\gamma_2-\gamma_1)}{\gamma_2-1}}$$

### Q65
#### Solution
Pour l'eau dans l'argon : $\gamma_1 = 5/3$, $\gamma_2\simeq4/3$ et $m_2/m_1\simeq18/40$. Au premier ordre :

$$\frac{\delta\gamma}{\gamma_1}=\epsilon\,\frac{(\gamma_1-1)(\gamma_2-\gamma_1)}{\gamma_1(\gamma_2-1)}$$

ce qui donne $\delta\gamma/\gamma_1\simeq-0{,}4\,\epsilon$. Pour la masse moyenne :

$$\frac{\delta m}{m_1}=\epsilon\,\frac{m_2-m_1}{m_1}$$

soit $\delta m/m_1\simeq-0{,}55\,\epsilon$. D'après (19) :

$$\begin{aligned}
\frac{\delta(c^2)}{c^2} &= \frac{\delta\gamma}{\gamma_1}-\frac{\delta m}{m_1}\\
&\simeq 0{,}15\,\epsilon
\end{aligned}$$

Pour $\epsilon = 0{,}5\times10^{-6}$, $\delta(c^2)/c^2\approx7\times10^{-8}$, soit $\delta c/c\approx4\times10^{-8}$.

Commentaire : les deux effets se compensent en partie (l'eau abaisse $\gamma$ mais allège le mélange). L'erreur relative induite sur $k_B$, $7\times10^{-8}$, est plus de dix fois inférieure à l'objectif de $10^{-6}$ : elle est négligeable, à condition que la teneur en eau reste contrôlée.

### Q66
#### Solution
Avec $x_{36}+x_{38}+x_{40} = 1$, $R_{38} = x_{38}/x_{36}$ et $R_{40} = x_{40}/x_{36}$ :

$$m_{mix}=\frac{m_{36}+R_{38}\,m_{38}+R_{40}\,m_{40}}{1+R_{38}+R_{40}}$$

En dérivant le logarithme :

$$\frac{\partial\ln m_{mix}}{\partial\ln R_{38}}=x_{38}\,\frac{m_{38}-m_{mix}}{m_{mix}}$$

$$\frac{\partial\ln m_{mix}}{\partial\ln R_{40}}=x_{40}\,\frac{m_{40}-m_{mix}}{m_{mix}}$$

D'où les deux contributions à l'incertitude relative sur $m_{mix}$ :

$$u_{38}=x_{38}\,\frac{|m_{38}-m_{mix}|}{m_{mix}}\,u_r(R_{38/36})$$

$$u_{40}=x_{40}\,\frac{|m_{40}-m_{mix}|}{m_{mix}}\,u_r(R_{40/36})$$

et, si elles sont indépendantes, $u_r(m_{mix}) = \sqrt{u_{38}^2+u_{40}^2}$.

Application numérique, avec $m_{mix} = 39{,}948$ (en g/mol) :

$$\begin{aligned}
u_{38} &\approx 6{,}3\times10^{-4}\times\frac{1{,}99}{39{,}9}\times6{,}1\times10^{-3}\\
&\approx 2\times10^{-7}
\end{aligned}$$

$$\begin{aligned}
u_{40} &\approx 0{,}996\times\frac{0{,}014}{39{,}9}\times1{,}6\times10^{-3}\\
&\approx 6\times10^{-7}
\end{aligned}$$

soit $u_r(m_{mix})\approx6\times10^{-7}$. Comme $^{40}$Ar domine, une erreur sur $R_{40/36}$ est en fait une erreur sur la petite fraction de $^{36}$Ar, plus léger de 4 unités de masse. Cette incertitude, du même ordre que l'objectif de $10^{-6}$, est un poste majeur du bilan : la composition isotopique doit être mesurée pour chaque échantillon.

## 6.2 — Effets systématiques : effet thermo-acoustique

### Q67
#### Solution
La loi des gaz parfaits, $P = \rho k_BT/m$, donne en différentiant le logarithme au premier ordre autour de $(P_0,\rho_0,T_0)$ :

$$\frac{p}{P_0}=\frac{\rho-\rho_0}{\rho_0}+\frac{\tau}{T_0}$$

La conservation de la masse de la tranche (Q2) donne $(\rho-\rho_0)/\rho_0 = -\partial u/\partial x$, d'où

$$\boxed{\frac{p}{P_0}-\frac{\tau}{T_0}+\frac{\partial u}{\partial x}=0}$$

### Q68
#### Solution
Pour l'unité de masse, l'identité thermodynamique s'écrit $\mathrm dh = T\,\mathrm ds_m+\mathrm dP/\rho$, où $s_m$ est l'entropie massique. Pour un gaz parfait, $\mathrm dh = c_P\,\mathrm dT$ (seconde loi de Joule). Donc

$$\mathrm ds_m=c_P\,\frac{\mathrm dT}{T}-\frac{\mathrm dP}{\rho\,T}$$

Au premier ordre autour de $(T_0,P_0,\rho_0)$, avec $\mathrm dT = \tau$ et $\mathrm dP = p$, la variation d'entropie massique vaut

$$\boxed{s=c_P\,\frac{\tau}{T_0}-\frac{p}{T_0\,\rho_0}}$$

### Q69
#### Solution
On fait un bilan d'énergie sur la tranche, de masse $\rho_0S\,\mathrm dx$, pendant $\mathrm dt$. Sans viscosité, elle reçoit le travail des forces de pression et un transfert thermique par conduction. Avec la loi de Fourier $j_Q = -\lambda\,\partial\tau/\partial x$ :

$$\delta Q=\left[j_Q(x)-j_Q(x+\mathrm dx)\right]S\,\mathrm dt$$

soit $\delta Q = \lambda\,(\partial^2\tau/\partial x^2)\,S\,\mathrm dx\,\mathrm dt$. Le premier principe s'écrit $\mathrm dU = \delta Q-P\,\mathrm dV$ et l'identité thermodynamique $\mathrm dU = T\,\mathrm dS-P\,\mathrm dV$. Donc $T_0\,\mathrm dS = \delta Q$ au premier ordre (l'entropie créée par la conduction est du second ordre en $\tau$). Avec $\mathrm dS = \rho_0S\,\mathrm dx\,(\partial s/\partial t)\,\mathrm dt$ :

$$\boxed{\rho_0T_0\,\frac{\partial s}{\partial t}=\lambda\,\frac{\partial^2\tau}{\partial x^2}}$$

### Q70
#### Solution
On reporte (21) dans (22), avec $T_0$ constant :

$$\rho_0c_P\,\frac{\partial\tau}{\partial t}-\frac{\partial p}{\partial t}=\lambda\,\frac{\partial^2\tau}{\partial x^2}$$

En divisant par $\rho_0c_Pc$ :

$$\frac1c\,\frac{\partial\tau}{\partial t}-l_h\,\frac{\partial^2\tau}{\partial x^2}=\frac{1}{c\rho_0c_P}\,\frac{\partial p}{\partial t}$$

avec

$$\boxed{l_h=\frac{\lambda}{\rho_0\,c_P\,c}}$$

c'est-à-dire $l_h = D_{th}/c$, où $D_{th} = \lambda/(\rho_0c_P)$ est la diffusivité thermique.

Application numérique pour l'argon à 273 K sous $P_0 = 1{,}0\times10^5$ Pa :

| grandeur | expression | valeur |
|---|---|---|
| $\rho_0$ | $P_0M/(RT_0)$ | $1{,}8\ \mathrm{kg\,m^{-3}}$ |
| $c_P$ | $5R/(2M)$ | $5{,}2\times10^2\ \mathrm{J\,kg^{-1}\,K^{-1}}$ |
| $c$ | Q6 | $3{,}1\times10^2\ \mathrm{m\,s^{-1}}$ |

$$\begin{aligned}
l_h &\approx \frac{0{,}0177}{1{,}8\times5{,}2\times10^{2}\times3{,}1\times10^{2}}\ \mathrm m\\
&\approx 6\times10^{-8}\ \mathrm m
\end{aligned}$$

C'est une longueur microscopique, comparable au libre parcours moyen des atomes sous 1 bar ; elle varie comme $1/P_0$.

### Q71
#### Solution
On cherche des solutions de la forme $e^{i(k_ax-\omega t)}$ pour la température, la pression et le déplacement, d'amplitudes $\hat\tau$, $\hat p$ et $\hat u$.

- L'équation (23) donne $(-i\omega/c+l_hk_a^2)\,\hat\tau = -i\omega\hat p/(c\rho_0c_P)$, soit

$$\hat\tau=\frac{\hat p}{\rho_0c_P}\;\frac{1}{1+i\,l_hk_a^2c/\omega}$$

- L'équation d'Euler (1), avec $v = \partial u/\partial t$, donne $-\rho_0\omega^2\hat u = -ik_a\hat p$, soit $\hat u = ik_a\hat p/(\rho_0\omega^2)$.
- L'équation (20) donne $ik_a\hat u = -\hat p/P_0+\hat\tau/T_0$.

Pour un gaz parfait, $\rho_0c_PT_0 = \gamma P_0/(\gamma-1)$. En combinant les trois relations :

$$\frac{k_a^2}{\rho_0\omega^2}=\frac{1}{P_0}-\frac{\gamma-1}{\gamma P_0}\;\frac{1}{1+i\,l_hk_a^2c/\omega}$$

Sans conduction ($l_h = 0$), on retrouve $k_a^2 = \rho_0\omega^2/(\gamma P_0)$, c'est-à-dire $k_a = k_0$ : la propagation est isentropique.

Au premier ordre en $l_h$, on remplace $l_hk_a^2c/\omega$ par $k_0l_h$, puis $1/(1+ik_0l_h)$ par $1-ik_0l_h$ :

$$\frac{k_a^2}{\rho_0\omega^2}=\frac{1}{\gamma P_0}\left[1+i(\gamma-1)k_0l_h\right]$$

$$\boxed{k_a^2=k_0^2\left(1+ik_0(\gamma-1)\,l_h\right)}$$

Avec cette valeur de $k_a$, $\tau = e^{i(k_ax-\omega t)}$ (associé à $p$ et $u$ de même forme) est bien solution.

### Q72
#### Solution
Le modèle phénoménologique donne (Q22) $k^2 = (\omega^2/c^2)/(1-i\omega\tau_r)\simeq k_0^2(1+i\omega\tau_r)$. Par identification avec Q71, $\omega\tau_r = (\gamma-1)k_0l_h = (\gamma-1)\,\omega l_h/c$ :

$$\boxed{\tau_r=\frac{(\gamma-1)\,l_h}{c}}$$

soit $\tau_r = (\gamma-1)\lambda/(\rho_0c_Pc^2)$. Numériquement, $\tau_r\approx\frac23\times6\times10^{-8}/310\approx1\times10^{-10}$ s. Pour $f\approx10$ kHz, $\omega\tau_r\approx10^{-5}$ : l'absorption dans le volume du gaz est très faible.

### Q73
#### Solution
La paroi, métallique et de grande capacité thermique, reste à température constante : $\tau = 0$ sur la paroi, alors que loin d'elle $\tau$ prend sa valeur adiabatique. Le raccordement se fait par la solution homogène de (23), $\frac1c\,\partial_t\tau = l_h\,\partial_x^2\tau$, qui est en $e^{-i\omega t}e^{-(1-i)x/\delta_{th}}$ : c'est une onde de diffusion thermique, d'épaisseur de pénétration

$$\delta_{th}=\sqrt{\frac{2\,l_h\,c}{\omega}}$$

c'est-à-dire $\delta_{th} = \sqrt{2D_{th}/\omega}$, la distance de diffusion de la chaleur pendant une période. Avec $D_{th} = l_hc\approx2\times10^{-5}\ \mathrm{m^2\,s^{-1}}$ et $f$ entre 4 et 11 kHz :

$$\delta_{th}\approx3\times10^{-5}\ \mathrm m$$

(37 µm à 4,4 kHz, 24 µm à 10,7 kHz, sous 100 kPa). On a $\delta_{th} = \sqrt{l_h\lambda/\pi}$ ($\lambda$ ici la longueur d'onde) : la couche est très mince devant $R_c$, mais épaisse devant $l_h$.

### Q74
#### Solution
**Convention.** La formule (24) est écrite avec la convention $e^{+i\omega t}$, comme (17) : c'est avec elle que sa partie réelle positive décrit une absorption et sa partie imaginaire la compressibilité accrue de la couche limite. Avec la convention $e^{-i\omega t}$ des parties 1 à 4, il faudrait $1-i$ au lieu de $1+i$ ; le résultat physique est le même.

**Condition de résonance.** Avec $e^{+i\omega t}$, l'équation d'Euler s'écrit $i\omega\rho_0\underline v = -\partial_r\underline p$, et la paroi d'impédance $\underline Z_a$ impose $\underline v_r = \underline p/\underline Z_a$ en $r = R_c$. On pose $\beta = \rho_0c/\underline Z_a$ :

$$\frac{\partial\underline p}{\partial r}(R_c)=-ik\beta\,\underline p(R_c)$$

Avec $\underline p\propto\sin(kr)/r$ et $x = kR_c$, cela donne

$$x\cot x-1=-i\beta x$$

Pour $\beta = 0$, on retrouve $\tan x = x$.

La dérivée du membre de gauche est $\cot x-x/\sin^2x$. En $x_n$, $\cot x_n = 1/x_n$ et $1/\sin^2x_n = 1+1/x_n^2$ : elle y vaut $-x_n$. Au premier ordre en $\beta$ :

$$x-x_n=i\beta$$

Avec (24), $i\beta = -\frac{1-i}{\sqrt2}(\gamma-1)\sqrt{k_0l_h}$. La partie imaginaire positive décrit l'amortissement (convention $e^{+i\omega t}$) ; la partie réelle négative est une **baisse** de la fréquence de résonance :

$$\boxed{\frac{\Delta f}{f_n}=-\frac{\gamma-1}{x_n}\sqrt{\frac{k_n\,l_h}{2}}}$$

avec $k_n = x_n/R_c$. Comme $l_h = \lambda k_BT_0/(m\,c_P\,c\,P_0)$ :

$$\frac{\Delta f}{f_n}=-(\gamma-1)\sqrt{\frac{\lambda\,k_BT_0}{2\,x_n\,R_c\,m\,c_P\,c\,P_0}}$$

Le décalage varie comme $-1/\sqrt{P_0}$. On peut aussi l'écrire $\Delta f/f_n = -(\gamma-1)\,\delta_{th}/(2R_c)$.

Application numérique sous 100 kPa pour le premier mode ($x_1 = 4{,}49$, $k_1\approx90\ \mathrm{m^{-1}}$, $f_1\approx4{,}4$ kHz) : $k_1l_h\approx5{,}6\times10^{-6}$ et

$$\begin{aligned}
\frac{\Delta f}{f_1} &\approx -\frac{2/3}{4{,}49}\sqrt{2{,}8\times10^{-6}}\\
&\approx -2{,}5\times10^{-4}
\end{aligned}$$

soit $\Delta f\approx-1$ Hz. Cette correction dépasse de plus de deux ordres de grandeur l'objectif de $10^{-6}$ : elle doit être calculée et contrôlée expérimentalement. La partie imaginaire de $x-x_n$ a la même valeur absolue : la demi-largeur de résonance due à la couche limite est égale au décalage, $g = |\Delta f|$.

### Q75
#### Solution
Le pic d'intensité est une lorentzienne (Q29) de demi-largeur $g$, dont le sommet est en $f_n+\Delta f = f_n-g$ : la couche limite élargit le pic et le décale vers les basses fréquences d'une quantité égale à sa demi-largeur (environ 1 Hz pour le premier mode sous 100 kPa).

| $f$ | $f_n-3g$ | $f_n-2g$ | $f_n-g$ | $f_n$ | $f_n+g$ |
|---|---|---|---|---|---|
| $I/I_{max}$ | 0,2 | 0,5 | 1 | 0,5 | 0,2 |

Méthodes pour déterminer le décalage :

- **par la largeur** : on mesure la largeur de chaque pic (Q62). Si la couche limite thermique domine les pertes, $\Delta f = -g$ donne directement la correction, et l'accord entre largeur mesurée et largeur calculée valide le modèle ;
- **par la pression** : $\Delta f\propto P_0^{-1/2}$. On mesure $f_n$ à plusieurs pressions et on ajuste $f_n(P_0) = f_n^{(0)}+A\,P_0^{-1/2}+\dots$, ce qui sépare cet effet des autres (dont celui du gaz réel, linéaire en $P_0$, section 6.3) ;
- **par les modes** : $\Delta f/f_n$ varie comme $f_n^{-1/2}$ ; après correction, tous les modes doivent donner la même célérité.

## 6.3 — Effets systématiques : gaz réel

### Q76
#### Solution
Pour une mole, $P = RT/(\bar V-b)-a/\bar V^2$. Le coefficient de compressibilité isotherme vérifie

$$\begin{aligned}
\frac{1}{\chi_T} &= -\bar V\left(\frac{\partial P}{\partial\bar V}\right)_T\\
&= \frac{RT\,\bar V}{(\bar V-b)^2}-\frac{2a}{\bar V^2}
\end{aligned}$$

La relation de Reech donne $\chi_S = \chi_T/\gamma$, donc $c^2 = 1/(\rho\chi_S) = \gamma/(\rho\chi_T)$, avec $\rho = M/\bar V$ :

$$\begin{aligned}
c^2 &= \frac{\gamma\,\bar V}{M}\left(\frac{RT\,\bar V}{(\bar V-b)^2}-\frac{2a}{\bar V^2}\right)\\
&= \frac{\gamma}{M}\left(\frac{RT\,\bar V^2}{(\bar V-b)^2}-\frac{2a}{\bar V}\right)
\end{aligned}$$

ce qui est la relation (27).

### Q77
#### Solution
À basse pression, $b/\bar V\ll1$ et $a/(RT\bar V)\ll1$. Au premier ordre, $(1-b/\bar V)^{-2}\simeq1+2b/\bar V$ :

$$c^2\simeq\frac{\gamma}{M}\left[RT+\frac{2\left(bRT-a\right)}{\bar V}\right]$$

et, à cet ordre, $1/\bar V\simeq P/(RT)$. À $\gamma$ fixé :

$$\boxed{c^2\simeq\frac{\gamma RT}{M}\left[1+\frac{2P}{RT}\left(b-\frac{a}{RT}\right)\right]}$$

Application numérique à 273 K sous 100 kPa :

| grandeur | valeur |
|---|---|
| $a$ | $1{,}4\ \mathrm{L^2\,bar\,mol^{-2}} = 0{,}14\ \mathrm{Pa\,m^6\,mol^{-2}}$ |
| $a/(RT)$ | $6{,}2\times10^{-5}\ \mathrm{m^3\,mol^{-1}}$ |
| $b$ | $3{,}2\times10^{-5}\ \mathrm{m^3\,mol^{-1}}$ |
| $P/(RT)$ | $44\ \mathrm{mol\,m^{-3}}$ |

$$\begin{aligned}
\frac{\delta(c^2)}{c^2} &\approx 2\times44\times\left(3{,}2-6{,}2\right)\times10^{-5}\\
&\approx -3\times10^{-3}
\end{aligned}$$

La correction est de l'ordre de $10^{-3}$, mille fois l'objectif : d'où l'extrapolation à pression nulle décrite par l'énoncé.

Remarque : pour un gaz de van der Waals, $\gamma$ dépend aussi de la pression. La capacité $\bar C_V$ reste égale à $3R/2$, mais $\bar C_P-\bar C_V\simeq R\,(1+2a/(RT\bar V))$, donc

$$\gamma\simeq\frac53\left(1+\frac45\,\frac{a}{RT\bar V}\right)$$

Le coefficient de $P/(RT)$ devient alors $2b-\frac65\,\frac{a}{RT}$, et la correction vaut environ $-4\times10^{-4}$ sous 100 kPa : elle reste très supérieure à $10^{-6}$.

## Bilan

**Acoustique (Q1–Q20).**

- Équation d'état $P_0 = \rho_0k_BT_0/m$ ; les relations $p = -\chi_S^{-1}\,\partial u/\partial x$ et $\rho_0\,\partial_tv+\partial_xp = 0$ donnent l'équation de d'Alembert.
- Célérité $c = \sqrt{\gamma k_BT_0/m}$, environ $3\times10^2$ m/s dans l'argon.
- Cavité linéaire : $\omega_n = n\pi c/L$. Cavité sphérique : $rp$ obéit à d'Alembert et la régularité au centre impose $a_+ = -a_-$.
- Paroi rigide : $\tan x_n = x_n$, avec $x_n$ entre $n\pi$ et $n\pi+\pi/2$, et $x_n = n\pi+\pi/2-1/(n\pi)+o(1/n)$.

**Pertes (Q21–Q30).**

- $k = \pm(\omega/c)(1+i\omega\tau_r/2)$ : onde amortie sur $2c/(\omega^2\tau_r)$, impédance $\underline Z\simeq\rho_0c(1-i\omega\tau_r/2)$.
- Cavité excitée : $a_- = a_+e^{2ikL}$ et $a_+ = p_0/(1-e^{2ikL})$ ; les résonances sont inchangées.
- Profil lorentzien de demi-largeur $\Delta\omega = \omega^2\tau_r/2$ ; la phase de la pression passe de $+\pi/2$ à $-\pi/2$ et s'annule à la résonance.

**Dispositif (Q31–Q62).**

- $k_B = 3m\omega_n^2R_c^2/(5T_0x_n^2)$ : il faut $5\times10^{-7}$ en relatif sur la pulsation et sur le rayon, $10^{-6}$ sur la température.
- Thermomètre : environ 1 m de fil de platine, résolution relative de $4\times10^{-7}$, travail à moins de 10 mK du point triple.
- Pont équilibré pour $R_T = mR_S$ ; incertitude de $3\times10^{-5}$ K pour $10^{-7}$ sur $m$.
- Microphone : $x\simeq-C_0U_0u/(\kappa D_0)$, environ $2\times10^{-10}$ m pour 1 V ; $u = U_0x/D_0$ ; sensibilité $U_0/(D_0M_S\omega_0^2)$, environ 1,5 mV/Pa.
- Détection synchrone : $X$ lorentzienne, $Y$ courbe de dispersion, cercle dans le plan $(X,Y)$. Figure 5 : $f_3\approx10\,701{,}8$ Hz, largeur à mi-hauteur environ 1,3 Hz.

**Effets systématiques (Q63–Q77).**

- Mélange : $c^2 = \gamma_{mix}k_BT/m_{mix}$ ; l'eau à $0{,}5\times10^{-6}$ ne modifie $c^2$ que de $7\times10^{-8}$.
- Isotopes : incertitudes de $2\times10^{-7}$ (rapport 38/36) et $6\times10^{-7}$ (rapport 40/36) sur la masse moyenne.
- Conduction : $l_h = \lambda/(\rho_0c_Pc)\approx6\times10^{-8}$ m et $\tau_r = (\gamma-1)l_h/c\approx10^{-10}$ s.
- Couche limite thermique d'environ 30 µm : décalage $\Delta f/f_1\approx-2{,}5\times10^{-4}$, égal à la demi-largeur.
- Gaz réel : correction de l'ordre de $10^{-3}$ sous 100 kPa, d'où l'extrapolation à pression nulle.
