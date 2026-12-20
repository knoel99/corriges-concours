# X PC — Physique A 2012 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | Claude Opus 5.5 | max · standard | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/591ac69ab5f12d4e08f0bc17d9528896ab3da100#diff-6f2c4b0477148914a490f4501116978e3fe3e8a3f0741fb53beda889afe0516a) |

## Présentation du sujet

L'épreuve « Oscillations d'une bulle » dure quatre heures, sans calculatrice ; les applications numériques se font à un chiffre significatif. Elle traite une bulle d'air dans l'eau comme un oscillateur : oscillations libres par une méthode énergétique (partie I), oscillations forcées par l'équation d'Euler linéarisée (partie II), amortissement par rayonnement acoustique quand l'eau est compressible (partie III), puis confrontation à une expérience (partie IV).

Les repères Q1–Q8, Q9–Q16, Q17–Q25 et Q26–Q35 correspondent respectivement aux questions I.1–I.8, II.1–II.8, III.1–III.9 et IV.1–IV.10 de l'énoncé.

Conventions : l'énoncé ne parle pas de tension superficielle, la pression est donc continue à la paroi de la bulle ; au premier ordre, les conditions à la paroi s'écrivent en $r=R_0$. En régime sinusoïdal, $x(t)=\operatorname{Re}\left(\underline{x}\,e^{i\omega t}\right)$.

## Partie I — Oscillations libres d'une bulle d'air

### Q1
#### Solution

**I.1** — L'air, gaz parfait de pression homogène $P_0+p_a$, subit une transformation adiabatique réversible : la loi de Laplace s'applique au volume $V_a$ de la bulle.

$$P\,V_a^{\gamma} = \text{cte}$$

Avec $V_a=\frac43\pi R^3$ et l'état d'équilibre $(P_0,R_0)$ :

$$\left(P_0+p_a\right)\left(R_0+r_1\right)^{3\gamma} = P_0\,R_0^{3\gamma}$$

$$1+\frac{p_a}{P_0} = \left(1+\frac{r_1}{R_0}\right)^{-3\gamma}$$

Au premier ordre en $r_1/R_0$, $1+p_a/P_0 = 1-3\gamma r_1/R_0$, d'où

$$\boxed{p_a(t) = -\frac{3\gamma P_0}{R_0}\,r_1(t)}$$

La surpression de l'air est opposée à l'élongation : la bulle qui gonfle se détend.

### Q2
#### Solution

**I.2** — On considère toute l'eau, comprise entre la paroi de la bulle et une surface lointaine où la pression vaut $P_0$. Les forces de pression extérieures à ce système s'exercent sur ces deux frontières.

- Sur la paroi, l'air exerce la pression $P_0+p_a$ (pression continue). Quand la paroi balaie le volume $dV_a$ vers l'extérieur, ces forces fournissent le travail $(P_0+p_a)\,dV_a$.
- L'eau est incompressible : son volume ne change pas, donc la frontière lointaine recule du même volume $dV_a$ contre la pression $P_0$, ce qui donne le travail $-P_0\,dV_a$.

$$\delta W = \left(P_0+p_a\right)dV_a - P_0\,dV_a$$

$$\boxed{\delta W = p_a\,dV_a}$$

### Q3
#### Solution

**I.3** — Au premier ordre, $dV_a = 4\pi R_0^2\,dr_1$. Avec Q1 :

$$\delta W = -\frac{3\gamma P_0}{R_0}\,r_1\times 4\pi R_0^2\,dr_1$$

$$\delta W = -12\pi\gamma P_0R_0\,r_1\,dr_1$$

$$\delta W = -d\left(6\pi\gamma P_0R_0\,r_1^2\right)$$

Le travail élémentaire est l'opposé de la différentielle d'une fonction de $r_1$ seule : les forces de pression qui s'exercent sur l'eau dérivent de l'énergie potentielle $U(r_1)=\frac12Kr_1^2$, nulle à l'équilibre, avec

$$\boxed{K = 12\pi\gamma P_0R_0}$$

### Q4
#### Solution

**I.4** — L'eau est incompressible, donc $\operatorname{div}\vec v=0$. Pour un champ radial $\vec v=v_1(r,t)\,\vec u_r$ :

$$\frac{1}{r^2}\,\frac{\partial\left(r^2v_1\right)}{\partial r} = 0$$

Ainsi $r^2v_1(r,t)$ ne dépend que de $t$ : le débit volumique $4\pi r^2v_1$ est le même à travers toute sphère centrée sur la bulle. La vitesse normale de l'eau est égale à celle de la paroi, $v_1(R(t),t)=\dot r_1$, soit au premier ordre $v_1(R_0,t)=\dot r_1$. D'où

$$\boxed{v_1(r,t) = \frac{R_0^2}{r^2}\,\dot r_1(t)}$$

### Q5
#### Solution

**I.5** — On somme sur l'eau ($r>R_0$ au premier ordre) par couches sphériques de volume $4\pi r^2\,dr$ :

$$E_c = \int_{R_0}^{+\infty}\frac12\,\rho_0\left(\frac{R_0^2\,\dot r_1}{r^2}\right)^2 4\pi r^2\,dr$$

$$E_c = 2\pi\rho_0R_0^4\,\dot r_1^2\int_{R_0}^{+\infty}\frac{dr}{r^2}$$

$$E_c = 2\pi\rho_0R_0^3\,\dot r_1^2$$

On a bien $E_c=\frac12M\dot r_1^2$, avec

$$\boxed{M = 4\pi\rho_0R_0^3}$$

$M$ vaut trois fois la masse d'eau déplacée par la bulle : c'est une masse ajoutée, celle de l'air étant négligeable.

### Q6
#### Solution

**I.6** — On applique le théorème de l'énergie cinétique à l'eau. Le fluide est parfait et incompressible : les forces intérieures ne travaillent pas, et la pesanteur est négligée. Seules travaillent les forces de pression aux frontières (Q2, Q3) :

$$dE_c = p_a\,dV_a$$

$$dE_c = -dU$$

L'énergie $\frac12M\dot r_1^2+\frac12Kr_1^2$ est donc constante. En dérivant par rapport au temps et en simplifiant par $\dot r_1$ :

$$\boxed{M\,\ddot r_1 + K\,r_1 = 0}$$

Le rayon oscille sinusoïdalement à la pulsation $\omega_0=\sqrt{K/M}$ :

$$\omega_0^2 = \frac{12\pi\gamma P_0R_0}{4\pi\rho_0R_0^3}$$

$$\omega_0^2 = \frac{3\gamma P_0}{\rho_0R_0^2}$$

Donc $\omega_0=c/R_0$, avec

$$\boxed{c = \sqrt{\frac{3\gamma P_0}{\rho_0}}}$$

### Q7
#### Solution

**I.7** — D'après Q6, $3\gamma P_0=\rho_0\,\omega_0^2R_0^2$. Reporté dans Q1 :

$$\boxed{p_a(t) = -\rho_0R_0\,\omega_0^2\,r_1(t)}$$

### Q8
#### Solution

**I.8** — Application numérique :

$$c = \sqrt{\frac{3\times 1{,}4\times 1{,}0\times 10^5}{1{,}0\times 10^3}}\ \text{m}\cdot\text{s}^{-1}$$

$$\boxed{c \approx 2\times 10^1\ \text{m}\cdot\text{s}^{-1}}$$

(plus précisément $\sqrt{420}\approx 20{,}5$ m·s⁻¹). La vitesse du son dans l'air vaut environ $3\times 10^2$ m·s⁻¹ (340 m·s⁻¹ à 20 °C) : $c$ est environ quinze fois plus petite.

**Pression homogène.** La durée de traversée de la bulle par le son dans l'air, $R_0/c_{\text{air}}$, se compare à la période $T_0=2\pi R_0/c$ :

$$\frac{R_0/c_{\text{air}}}{T_0} = \frac{c}{2\pi\,c_{\text{air}}}$$

$$\frac{c}{2\pi\,c_{\text{air}}} \approx 10^{-2}$$

La pression s'égalise dans la bulle bien plus vite qu'elle ne varie : elle y est homogène. De façon équivalente, la longueur d'onde dans l'air à la fréquence d'oscillation vaut environ $10^2R_0$. Ce rapport ne dépend pas de $R_0$ : l'approximation vaut quelle que soit la taille de la bulle.

**Bulle millimétrique** ($R_0\approx 1$ mm) :

$$f_0 = \frac{c}{2\pi R_0}$$

$$\boxed{f_0 \approx 3\times 10^3\ \text{Hz}}$$

L'ordre de grandeur est le kilohertz, au milieu du domaine audible (de 20 Hz à 20 kHz) et dans la zone où l'oreille est la plus sensible : les bulles s'entendent, c'est le glouglou de l'eau qui coule.

## Partie II — Oscillations forcées

### Q9
#### Solution

**II.1** — L'équation d'Euler s'applique à l'eau, fluide parfait de masse volumique uniforme $\rho_0$, la pesanteur étant négligée :

$$\rho_0\left(\frac{\partial\vec v}{\partial t}+\left(\vec v\cdot\overrightarrow{\operatorname{grad}}\right)\vec v\right) = -\overrightarrow{\operatorname{grad}}\,P$$

Le terme convectif est du second ordre en $v_1$, quantité infinitésimale : on le néglige. $P_0$ est uniforme et la vitesse est radiale, $\vec v=v_1\,\vec u_r$. La projection sur $\vec u_r$ donne

$$\boxed{\rho_0\,\frac{\partial v_1}{\partial t} = -\frac{\partial p_1}{\partial r}}$$

### Q10
#### Solution

**II.2** — Le résultat de I.4, $v_1=R_0^2\dot r_1/r^2$, ne repose que sur l'incompressibilité et la symétrie sphérique : il reste valable. Donc

$$\frac{\partial p_1}{\partial r} = -\frac{\rho_0R_0^2\,\ddot r_1(t)}{r^2}$$

On intègre de $r$ à l'infini, où $p_1$ tend vers $p_e(t)$ :

$$p_e(t)-p_1(r,t) = -\frac{\rho_0R_0^2\,\ddot r_1(t)}{r}$$

$$\boxed{p_1(r,t) = p_e(t)+\frac{\rho_0R_0^2\,\ddot r_1(t)}{r}}$$

### Q11
#### Solution

**II.3** — À la surface de la bulle ($r=R_0$ au premier ordre) :

$$p_1(R_0,t) = p_e(t)+\rho_0R_0\,\ddot r_1(t)$$

La pression est continue à la paroi : $p_1(R_0,t)=p_a(t)$, et $p_a=-\rho_0R_0\,\omega_0^2r_1$ d'après I.7. En divisant par $\rho_0R_0$ :

$$\boxed{\ddot r_1+\omega_0^2\,r_1 = -\frac{p_e(t)}{\rho_0R_0}}$$

Pour $p_e=0$, on retrouve $\ddot r_1+\omega_0^2r_1=0$, l'équation de I.6 : oscillations libres à la pulsation $\omega_0=c/R_0$.

### Q12
#### Solution

**II.4** — En notation complexe, $\underline{p_e}=p_{e0}$ et $\ddot r_1$ devient $-\omega^2\underline{r_1}$ :

$$\left(\omega_0^2-\omega^2\right)\underline{r_1} = -\frac{p_{e0}}{\rho_0R_0}$$

$$\underline{r_1} = -\frac{p_{e0}}{\rho_0R_0\left(\omega_0^2-\omega^2\right)}$$

On écrit $r_1(t)=r_{10}\cos(\omega t+\alpha)$ avec $r_{10}\geq 0$. L'amplitude vaut

$$\boxed{r_{10} = \frac{p_{e0}}{\rho_0R_0\left|\omega_0^2-\omega^2\right|}}$$

et la phase :

- pour $\omega<\omega_0$, $\alpha=\pi$ : le rayon est en opposition de phase avec la surpression imposée (la bulle est comprimée quand $p_e>0$) ;
- pour $\omega>\omega_0$, $\alpha=0$ : le rayon est en phase avec la surpression (régime dominé par l'inertie de l'eau).

En $\omega=\omega_0$, l'amplitude diverge : ce modèle sans amortissement prédit une résonance infinie, que la partie III régularise.

### Q13
#### Solution

**II.5** — Le microphone mesure $p_m(t)=p_1(d,t)$. D'après II.2 :

$$\boxed{p_m(t) = p_e(t)+\frac{\rho_0R_0^2}{d}\,\ddot r_1(t)}$$

Comme $\rho_0R_0\ddot r_1=p_a-p_e$ (II.3), on peut aussi écrire

$$p_m(t) = p_e(t)+\frac{R_0}{d}\left(p_a(t)-p_e(t)\right)$$

### Q14
#### Solution

**II.6** — En régime forcé, $\ddot r_1$ devient $-\omega^2\underline{r_1}$, avec $\underline{r_1}$ obtenu en II.4 :

$$\frac{\rho_0R_0^2}{d}\left(-\omega^2\,\underline{r_1}\right) = \frac{R_0}{d}\,\frac{\omega^2}{\omega_0^2-\omega^2}\,p_{e0}$$

$$\underline{p_m} = p_{e0}\left(1+\frac{R_0}{d}\,\frac{\omega^2}{\omega_0^2-\omega^2}\right)$$

$$\underline{p_m} = p_{e0}\,\frac{\omega_0^2-\left(1-\dfrac{R_0}{d}\right)\omega^2}{\omega_0^2-\omega^2}$$

Cette amplitude complexe est réelle (signal en phase ou en opposition de phase avec $p_e$). Son module vaut

$$\boxed{p_{m0} = p_{e0}\,\frac{\left|\omega_0^2-\left(1-\dfrac{R_0}{d}\right)\omega^2\right|}{\left|\omega_0^2-\omega^2\right|}}$$

### Q15
#### Solution

**II.7** — Pour $d=2R_0$, en posant $x=\omega/\omega_0$ :

$$\frac{p_{m0}}{p_{e0}} = \frac{\left|1-x^2/2\right|}{\left|1-x^2\right|}$$

Étude de la fonction :

- en $x=0$, elle vaut 1, avec une tangente horizontale (développement $1+x^2/2$) ;
- pour $0<x<1$, elle vaut $1+\frac{x^2/2}{1-x^2}$ : elle croît, et tend vers l'infini quand $x$ tend vers 1 (asymptote verticale, résonance) ;
- pour $1<x<\sqrt2$, elle vaut $\frac{1-x^2/2}{x^2-1}$ et décroît de $+\infty$ à 0 ;
- en $x=\sqrt2$, elle s'annule (antirésonance) : au point du microphone, l'onde émise par la bulle compense exactement la surpression imposée ; la courbe touche l'axe en formant un point anguleux ;
- pour $x>\sqrt2$, elle vaut $\frac12-\frac{1}{2\left(x^2-1\right)}$ : elle croît vers l'asymptote horizontale d'ordonnée $\frac12$, atteinte par valeurs inférieures.

Valeurs pour le tracé :

| $x=\omega/\omega_0$ | $p_{m0}/p_{e0}$ |
|---|---|
| 0 | 1 |
| 0,5 | 1,17 |
| 0,8 | 1,89 |
| 0,9 | 3,13 |
| 1 | asymptote verticale |
| 1,1 | 1,88 |
| 1,2 | 0,64 |
| 1,3 | 0,22 |
| $\sqrt2\approx 1{,}41$ | 0 |
| 1,5 | 0,10 |
| 2 | 0,33 |
| 3 | 0,44 |
| $x\to+\infty$ | limite 0,5 |

La courbe monte doucement de 1, part à l'infini en $x=1$, redescend jusqu'à s'annuler en $x=\sqrt2$, puis remonte lentement vers $\frac12$.

### Q16
#### Solution

**II.8** — C'est la pesanteur, négligée dans tout le problème : la poussée d'Archimède, très supérieure au poids de l'air, ferait monter la bulle jusqu'à la surface. Le filet de tulle la maintient immobile, à distance fixe du microphone.

## Partie III — Modélisation de l'amortissement

### Q17
#### Solution

**III.1** — On linéarise au premier ordre en $\rho_1$, $p_1$ et $\vec v_1$, la pesanteur étant négligée.

Conservation de la masse, $\frac{\partial\rho}{\partial t}+\operatorname{div}\left(\rho\vec v\right)=0$, en négligeant le terme $\rho_1\vec v_1$ du second ordre :

$$\frac{\partial\rho_1}{\partial t}+\rho_0\operatorname{div}\vec v_1 = 0$$

Équation d'Euler, en négligeant le terme convectif et $\rho_1\,\partial\vec v_1/\partial t$ :

$$\rho_0\,\frac{\partial\vec v_1}{\partial t} = -\overrightarrow{\operatorname{grad}}\,p_1$$

Avec $\rho_1=p_1/c_s^2$, on dérive la première par rapport au temps et on y reporte la divergence de la seconde :

$$\frac{1}{c_s^2}\,\frac{\partial^2p_1}{\partial t^2}+\operatorname{div}\left(\rho_0\,\frac{\partial\vec v_1}{\partial t}\right) = 0$$

$$\boxed{\Delta p_1-\frac{1}{c_s^2}\,\frac{\partial^2p_1}{\partial t^2} = 0}$$

### Q18
#### Solution

**III.2** — On pose $u=t-\frac{r-R_0}{c_s}$ et $w=t+\frac{r-R_0}{c_s}$, de sorte que $r\,p_1=\varphi(u)+\psi(w)$. Comme $\partial u/\partial r=-1/c_s$ et $\partial w/\partial r=1/c_s$ :

$$\frac{\partial^2\left(r\,p_1\right)}{\partial r^2} = \frac{1}{c_s^2}\left(\ddot\varphi(u)+\ddot\psi(w)\right)$$

et, $r$ étant indépendant de $t$ :

$$\frac{\partial^2p_1}{\partial t^2} = \frac1r\left(\ddot\varphi(u)+\ddot\psi(w)\right)$$

Avec l'expression (3) du laplacien :

$$\Delta p_1 = \frac{1}{r\,c_s^2}\left(\ddot\varphi(u)+\ddot\psi(w)\right)$$

$$\Delta p_1 = \frac{1}{c_s^2}\,\frac{\partial^2p_1}{\partial t^2}$$

La forme (4) vérifie donc l'équation de d'Alembert pour $r\neq 0$, en particulier dans toute l'eau, quelles que soient les fonctions $\varphi$ et $\psi$ deux fois dérivables.

### Q19
#### Solution

**III.3** — Le terme en $\varphi$ est une onde sphérique divergente : émise par la bulle, elle s'en éloigne à la célérité $c_s$. Le terme en $\psi$ est une onde convergente qui viendrait de l'infini vers la bulle. Pour des oscillations libres, la bulle est la seule source : aucune onde ne vient de l'infini (causalité, condition de rayonnement). On pose donc $\psi=0$ :

$$\boxed{p_1(r,t) = \frac1r\,\varphi\left(t-\frac{r-R_0}{c_s}\right)}$$

### Q20
#### Solution

**III.4** — L'équation d'Euler linéarisée de III.1, projetée sur $\vec u_r$ pour l'écoulement radial, s'écrit

$$\rho_0\,\frac{\partial v_1}{\partial t} = -\frac{\partial p_1}{\partial r}$$

À la paroi, la vitesse de l'eau est celle de l'interface : $v_1(R_0,t)=\dot r_1(t)$ au premier ordre. En dérivant à $r=R_0$ fixé, $\frac{\partial v_1}{\partial t}(R_0,t)=\ddot r_1(t)$, d'où

$$\boxed{\rho_0\,\ddot r_1(t) = -\left(\frac{\partial p_1}{\partial r}\right)_{r=R_0}}$$

Écrire la condition en $R_0$ au lieu de $R(t)$ ne néglige que des termes du second ordre.

### Q21
#### Solution

**III.5** — On dérive la forme de III.3, $\dot\varphi$ désignant la dérivée de $\varphi$ par rapport à son argument :

$$\frac{\partial p_1}{\partial r} = -\frac{1}{r^2}\,\varphi\left(t-\frac{r-R_0}{c_s}\right)-\frac{1}{r\,c_s}\,\dot\varphi\left(t-\frac{r-R_0}{c_s}\right)$$

En $r=R_0$, l'argument vaut $t$ :

$$\boxed{-\left(\frac{\partial p_1}{\partial r}\right)_{r=R_0} = \frac{\varphi(t)}{R_0^2}+\frac{\dot\varphi(t)}{R_0\,c_s}}$$

### Q22
#### Solution

**III.6** — La pression est continue à la paroi : $p_1(R_0,t)=p_a(t)$. Or $p_1(R_0,t)=\varphi(t)/R_0$, donc

$$\boxed{\varphi(t) = R_0\,p_a(t)}$$

La relation de I.7 ne fait intervenir que le gaz : elle reste valable quand l'eau est compressible. D'où

$$\boxed{\varphi(t) = -\rho_0R_0^2\,\omega_0^2\,r_1(t)}$$

### Q23
#### Solution

**III.7** — On reporte III.5 puis III.6 dans l'équation (5) :

$$\rho_0\,\ddot r_1 = \frac{\varphi}{R_0^2}+\frac{\dot\varphi}{R_0\,c_s}$$

$$\rho_0\,\ddot r_1 = -\rho_0\,\omega_0^2\,r_1-\frac{\rho_0\,\omega_0^2R_0}{c_s}\,\dot r_1$$

$$\ddot r_1+\frac{\omega_0^2R_0}{c_s}\,\dot r_1+\omega_0^2\,r_1 = 0$$

C'est la forme (6) si $\frac{\omega_0}{Q}=\frac{\omega_0^2R_0}{c_s}$, soit $Q=\frac{c_s}{\omega_0R_0}$. Comme $\omega_0R_0=c$ :

$$\boxed{Q = \frac{c_s}{c}}$$

Application numérique :

$$Q = \frac{1{,}5\times 10^3}{20}$$

$$\boxed{Q \approx 7\times 10^1}$$

(avec $c=20{,}5$ m·s⁻¹, $Q\approx 73$). Comme $Q\gg 1$, l'amortissement est faible : l'amplitude est divisée par $e$ en $Q/\pi\approx 20$ périodes.

### Q24
#### Solution

**III.8** — L'eau est incompressible si $\rho_1=p_1/c_s^2$ est nul à surpression finie, c'est-à-dire dans la limite $c_s\to+\infty$. Alors $Q=c_s/c\to+\infty$ et le terme d'amortissement disparaît de (6) :

$$\ddot r_1+\omega_0^2\,r_1 = 0$$

C'est l'équation de I.6. Dans cette limite, $p_1=\varphi(t)/r$ n'a plus de retard. Comme $\ddot r_1=-\omega_0^2r_1$, la relation de III.6 s'écrit $\varphi=\rho_0R_0^2\,\ddot r_1$ : on retrouve aussi le champ de pression de II.2 pour $p_e=0$.

### Q25
#### Solution

**III.9** — L'eau reste un fluide parfait et l'air subit des transformations réversibles : aucune dissipation locale n'est modélisée. L'amortissement vient du **rayonnement acoustique** : la bulle qui pulse émet dans l'eau une onde sphérique divergente, qui emporte de l'énergie jusqu'à l'infini. C'est un amortissement par rayonnement, qui n'existe que parce que l'eau est compressible.

## Partie IV — Étude expérimentale des oscillations forcées

### Q26
#### Solution

**IV.1** — On reporte $p_e=p_{e0}\cos(\omega t-\vec k\cdot\vec r)$ dans l'équation de d'Alembert : $\Delta p_e=-|\vec k|^2p_e$ et $\partial^2p_e/\partial t^2=-\omega^2p_e$. L'onde plane est solution si et seulement si

$$\boxed{|\vec k| = \frac{\omega}{c_s}}$$

### Q27
#### Solution

**IV.2** — L'équation de d'Alembert est linéaire. L'onde plane en est solution grâce à la relation de IV.1. Le terme $\frac1r\,\varphi\left(t-\frac{r-R_0}{c_s}\right)$ en est solution pour $r\neq 0$ (III.2), donc dans toute l'eau. Par superposition, leur somme (7) est solution : c'est l'onde incidente plus l'onde diffusée par la bulle.

### Q28
#### Solution

**IV.3** — Au voisinage de la bulle, l'approximation $\cos(\omega t-\vec k\cdot\vec r)\simeq\cos(\omega t)$ rend le terme incident uniforme, donc de dérivée radiale nulle.

- L'équation (5) est l'équation d'Euler linéarisée écrite à la paroi ; elle ne dépend pas de la forme de $p_1$ : III.4 est inchangé.
- La dérivée radiale de $p_1$ en $R_0$ ne provient que du terme diffusé : III.5 est inchangé.

La correction suivante du terme incident est d'ordre $|\vec k|R_0$. Elle est proportionnelle au cosinus de l'angle entre le vecteur d'onde et la position : de moyenne nulle sur la sphère, elle n'excite pas le mode radial.

Le haut-parleur modifie la continuité de la pression à la paroi, qui s'écrit maintenant

$$p_{e0}\cos(\omega t)+\frac{\varphi(t)}{R_0} = p_a(t)$$

$$\boxed{\varphi(t) = R_0\left(p_a(t)-p_{e0}\cos(\omega t)\right)}$$

On utilise $p_a=-\rho_0R_0\,\omega_0^2r_1$ (I.7) et $c_s=Q\,\omega_0R_0$ (III.7). L'équation (5) multipliée par $R_0^2$ et la relation précédente forment le système

$$\boxed{\rho_0R_0^2\,\ddot r_1 = \varphi+\frac{\dot\varphi}{Q\,\omega_0}}$$

$$\boxed{\varphi = -\rho_0R_0^2\,\omega_0^2\,r_1-R_0\,p_{e0}\cos(\omega t)}$$

Seule la première est différentielle ; la seconde relie $\varphi$ et $r_1$ au même instant. En éliminant $\varphi$, on obtient un oscillateur amorti forcé :

$$\ddot r_1+\frac{\omega_0}{Q}\,\dot r_1+\omega_0^2\,r_1 = -\frac{p_{e0}}{\rho_0R_0}\left(\cos(\omega t)-\frac{\omega}{Q\,\omega_0}\sin(\omega t)\right)$$

### Q29
#### Solution

**IV.4** — Avec $\underline{p_e}=p_{e0}$, le système devient

$$-\rho_0R_0^2\,\omega^2\,\underline{r_1} = \left(1+\frac{i\omega}{Q\,\omega_0}\right)\underline{\varphi}$$

$$\underline{\varphi} = -\rho_0R_0^2\,\omega_0^2\,\underline{r_1}-R_0\,p_{e0}$$

En reportant la seconde équation dans la première :

$$\rho_0R_0^2\left(\omega_0^2-\omega^2+\frac{i\omega\omega_0}{Q}\right)\underline{r_1} = -R_0\,p_{e0}\left(1+\frac{i\omega}{Q\,\omega_0}\right)$$

$$\boxed{\underline{r_1} = -\frac{p_{e0}}{\rho_0R_0}\;\frac{1+\dfrac{i\omega}{Q\,\omega_0}}{\omega_0^2-\omega^2+\dfrac{i\omega\omega_0}{Q}}}$$

puis, par la première équation :

$$\boxed{\underline{\varphi} = \frac{R_0\,p_{e0}\,\omega^2}{\omega_0^2-\omega^2+\dfrac{i\omega\omega_0}{Q}}}$$

Les amplitudes restent finies à la résonance : en $\omega=\omega_0$, $\underline{\varphi}=-iQR_0\,p_{e0}$.

### Q30
#### Solution

**IV.5** — Au microphone, à la position $\vec d$ :

$$p_m(t) = p_{e0}\cos\left(\omega t-\vec k\cdot\vec d\right)+\frac1d\,\varphi\left(t-\frac{d-R_0}{c_s}\right)$$

Comme $|\vec k|d\ll 1$, les déphasages $\vec k\cdot\vec d$ et $\omega(d-R_0)/c_s=|\vec k|(d-R_0)$ sont négligeables :

$$\underline{p_m} = p_{e0}+\frac{\underline{\varphi}}{d}$$

$$\boxed{\underline{p_m} = p_{e0}\left(1+\frac{R_0}{d}\;\frac{\omega^2}{\omega_0^2-\omega^2+\dfrac{i\omega\omega_0}{Q}}\right)}$$

soit encore

$$\underline{p_m} = p_{e0}\;\frac{\omega_0^2-\left(1-\dfrac{R_0}{d}\right)\omega^2+\dfrac{i\omega\omega_0}{Q}}{\omega_0^2-\omega^2+\dfrac{i\omega\omega_0}{Q}}$$

Dans la limite incompressible, $c_s\to+\infty$ donc $Q\to+\infty$ (III.8). Les termes imaginaires disparaissent, et le module de $\underline{p_m}$ redonne exactement le $p_{m0}$ de II.6.

### Q31
#### Solution

**IV.6** — Lecture de la figure 1 (à un chiffre significatif ; le module est en unité arbitraire, seuls les rapports comptent).

**Pulsation propre.** Le module passe par un maximum vers 990 Hz, et le cosinus de la phase s'annule à la même fréquence en passant de $+1$ à $-1$. C'est attendu : en $\omega=\omega_0$, $\underline{p_m}/p_{e0}=1-iQR_0/d$ est presque imaginaire pur. Donc $f_0\approx 1{,}0\times 10^3$ Hz et

$$\omega_0 = 2\pi f_0$$

$$\boxed{\omega_0 \approx 6\times 10^3\ \text{rad}\cdot\text{s}^{-1}}$$

**Facteur de qualité.** Près de la résonance, le terme de la bulle domine et $\left|\underline{p_m}\right|$ est proportionnel à $1/\sqrt{4\varepsilon^2+1/Q^2}$, avec $\varepsilon=(\omega-\omega_0)/\omega_0$. La largeur du pic à $1/\sqrt2$ du maximum vaut donc $\Delta f=f_0/Q$. Le maximum vaut environ 0,083 ; le niveau $0{,}083/\sqrt2\approx 0{,}06$ est atteint vers 975 Hz et vers 1005 Hz, soit $\Delta f\approx 30$ Hz :

$$Q = \frac{f_0}{\Delta f}$$

$$\boxed{Q \approx 3\times 10^1}$$

**Rapport $d/R_0$.** À la résonance, $p_{m0}/p_{e0}=\sqrt{1+\left(QR_0/d\right)^2}$, voisin de $QR_0/d$. La courbe « haut-parleur seul » donne $p_{e0}\approx 0{,}009$, et le maximum avec bulle vaut environ 0,083, soit un rapport voisin de 9 :

$$\frac{Q\,R_0}{d} \approx 9$$

$$\boxed{\frac{d}{R_0} \approx 3}$$

Les ailes de la courbe le confirment. À 900 Hz, le modèle avec $d/R_0=3$ donne $p_{m0}/p_{e0}\approx 2{,}6$, pour environ 2 mesuré. À 1100 Hz, il donne environ 0,8 avec un cosinus de la phase voisin de $-0{,}9$, pour environ 0,6 et $-0{,}9$ mesurés. L'antirésonance, en $\omega_0/\sqrt{1-R_0/d}\approx 1{,}2\,\omega_0$, est hors de la figure.

### Q32
#### Solution

**IV.7** — D'après I.6, $R_0=c/\omega_0$ :

$$R_0 \approx \frac{20}{6\times 10^3}\ \text{m}$$

$$\boxed{R_0 \approx 3\times 10^{-3}\ \text{m}}$$

La bulle a un rayon de 3 mm environ, et le microphone est à $d\approx 3R_0\approx 1$ cm de son centre.

La longueur d'onde dans l'eau vaut $\lambda=c_s/f_0\approx 1{,}5$ m, très grande devant $R_0$ :

$$|\vec k|\,R_0 = \frac{\omega_0R_0}{c_s}$$

$$|\vec k|\,R_0 = \frac{c}{c_s}$$

$$|\vec k|\,R_0 \approx 1\times 10^{-2}$$

La phase de l'onde incidente varie d'environ $10^{-2}$ rad sur la bulle : la surpression imposée est uniforme à sa surface, l'hypothèse est légitime. De même, $|\vec k|\,d\approx 4\times 10^{-2}\ll 1$ justifie l'approximation de IV.5.

### Q33
#### Solution

**IV.8** — Le modèle de III.7 prédit $Q=c_s/c\approx 7\times 10^1$, et l'expérience donne $Q\approx 3\times 10^1$. L'ordre de grandeur est correct, mais l'amortissement mesuré est deux à trois fois plus fort :

$$\frac{1}{Q_{\text{exp}}} \approx 3\times 10^{-2}$$

$$\frac{1}{Q_{\text{ray}}} \approx 1{,}4\times 10^{-2}$$

Le rayonnement acoustique n'explique qu'environ la moitié des pertes. D'autres mécanismes dissipent l'énergie : les échanges thermiques entre l'air et l'eau (IV.9), la viscosité de l'eau, le contact avec le filet. Le modèle, qui ne retient qu'une voie de pertes, fournit une borne supérieure de $Q$.

### Q34
#### Solution

**IV.9** — La **conduction thermique** entre l'air de la bulle et l'eau. L'eau, de capacité thermique bien plus grande, garde une température quasi constante à la paroi. Pendant une oscillation, la chaleur diffuse dans une couche limite thermique d'épaisseur $\delta\approx\sqrt{2D/\omega_0}$, où $D\approx 2\times 10^{-5}$ m²·s⁻¹ est la diffusivité thermique de l'air. On trouve $\delta\approx 10^{-4}$ m, petit mais non négligeable devant $R_0\approx 3$ mm. Dans cette couche, la transformation n'est pas adiabatique, et l'échange de chaleur sous un écart de température fini est irréversible.

Conséquences sur la dynamique :

- l'entropie créée dissipe de l'énergie mécanique : l'amortissement augmente et $Q$ diminue, ce qui contribue à l'écart observé en IV.8 ;
- la transformation se situe entre l'adiabatique et l'isotherme : la raideur effective du gaz est un peu plus faible que $K=12\pi\gamma P_0R_0$, donc la fréquence de résonance est légèrement plus basse que $c/(2\pi R_0)$.

### Q35
#### Solution

**IV.10** — **Points communs.**

- Dans les deux cas, un oscillateur harmonique faiblement amorti, de pulsation propre $\omega_0$, est forcé par une onde plane incidente. Sa réponse obéit à la même loi de résonance, de dénominateur $\omega_0^2-\omega^2+i\omega\omega_0/Q$.
- Le diffuseur est beaucoup plus petit que la longueur d'onde : $|\vec k|R_0\ll 1$ pour la bulle, comme la taille de l'atome devant la longueur d'onde lumineuse.
- L'oscillateur réémet une onde sphérique divergente, qui se superpose à l'onde incidente : le champ mesuré est la somme des deux, d'où les interférences observées au microphone.
- Le champ réémis est proportionnel à l'« accélération » de la source : la surpression diffusée $\rho_0R_0^2\ddot r_1/r$ est proportionnelle à l'accélération volumique de la bulle, comme le champ dipolaire est proportionnel à $\ddot p$. L'amplitude diffusée a donc la même dépendance en fréquence, $\omega^2/(\omega_0^2-\omega^2+i\omega\omega_0/Q)$ : en $\omega^2$ à basse fréquence (comme la diffusion Rayleigh), constante à haute fréquence (comme la diffusion Thomson), résonante en $\omega_0$.
- L'énergie emportée par l'onde réémise amortit l'oscillateur : c'est l'analogue de l'amortissement par rayonnement de l'électron.

**Différences.**

- L'onde acoustique est scalaire et longitudinale, et se propage dans un milieu matériel ; l'onde électromagnétique est vectorielle et transverse, et se propage aussi dans le vide.
- La bulle qui pulse est une source monopolaire : elle rayonne de façon isotrope. L'électron est un dipôle oscillant : son rayonnement est anisotrope, en $\sin\theta$, nul dans l'axe du dipôle, et polarisé. Un rayonnement électromagnétique monopolaire n'existe pas, car la charge se conserve.
- La force de rappel de la bulle vient de la compressibilité du gaz, et son inertie est celle de l'eau mise en mouvement (masse ajoutée $M$), c'est-à-dire du milieu même où se propage l'onde. L'électron porte sa propre masse et subit une force de rappel élastique.
- Le couplage au milieu est fort pour la bulle ($Q\approx 70$ par rayonnement seul) et très faible pour l'électron (facteur de qualité radiatif de l'ordre de $10^7$ dans le visible). Dans les deux cas, d'autres pertes s'ajoutent au rayonnement : échanges thermiques pour la bulle, collisions pour l'électron.

## Bilan

**Partie I — oscillations libres.**

- Loi de Laplace linéarisée : $p_a=-3\gamma P_0\,r_1/R_0$, puis $p_a=-\rho_0R_0\,\omega_0^2r_1$.
- Énergie potentielle $\frac12Kr_1^2$, avec $K=12\pi\gamma P_0R_0$.
- Écoulement incompressible $v_1=R_0^2\dot r_1/r^2$ et masse ajoutée $M=4\pi\rho_0R_0^3$.
- Pulsation de Minnaert $\omega_0=c/R_0$, avec $c=\sqrt{3\gamma P_0/\rho_0}\approx 20$ m·s⁻¹.
- Environ 3 kHz pour une bulle de 1 mm de rayon : un son audible.

**Partie II — oscillations forcées.**

- Champ de pression $p_1=p_e+\rho_0R_0^2\ddot r_1/r$.
- Oscillateur forcé $\ddot r_1+\omega_0^2r_1=-p_e/(\rho_0R_0)$, résonance infinie en $\omega_0$.
- Signal du microphone : $p_{m0}=p_{e0}\left|\omega_0^2-(1-R_0/d)\omega^2\right|/\left|\omega_0^2-\omega^2\right|$.
- Pour $d=2R_0$, antirésonance en $\omega=\sqrt2\,\omega_0$ et limite $\frac12$ à haute fréquence.
- Le filet compense la poussée d'Archimède.

**Partie III — amortissement.**

- Équation de d'Alembert et onde sphérique divergente $\varphi\left(t-(r-R_0)/c_s\right)/r$.
- Raccord à la paroi : $\varphi=R_0\,p_a$.
- Amortissement par rayonnement acoustique, $Q=c_s/c\approx 70$, infini dans la limite incompressible.

**Partie IV — expérience.**

- Relation de dispersion $|\vec k|=\omega/c_s$.
- Amplitude complexe au microphone : $\underline{p_m}=p_{e0}\left(1+\frac{R_0}{d}\frac{\omega^2}{\omega_0^2-\omega^2+i\omega\omega_0/Q}\right)$.
- Mesures : $f_0\approx 1$ kHz, $Q\approx 30$ et $d/R_0\approx 3$, d'où un rayon de 3 mm environ.
- Forçage uniforme sur la bulle, car $|\vec k|R_0=c/c_s\approx 10^{-2}$.
- Amortissement réel supérieur au seul rayonnement, en raison des échanges thermiques.
- Analogie avec la diffusion d'une onde lumineuse par l'électron élastiquement lié.
