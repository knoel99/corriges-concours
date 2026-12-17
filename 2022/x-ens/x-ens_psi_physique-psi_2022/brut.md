# X-ENS PSI — Physique PSI 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/8c4ebec1d31e034ad5dd47bd0055fc73b43a1eda#diff-4f9b1d45552e02909d6c461ad4b8cd92e257c7e942fa4c5c98d839bf87777109) |

## Présentation du sujet

Épreuve de Physique de la filière PSI du concours X-ENS, session 2022 (épreuve XSR, mercredi 27 avril 2022, 08 h–12 h, durée 4 h, **calculatrice non autorisée**). Le sujet, « Étude et mesure des séismes », comporte 16 pages et **49 questions** en quatre parties :

- **Partie I — Ondes mécaniques dans les solides** (Q1–Q8) : loi de Hooke et module de Young, équation de d'Alembert des ondes de compression-dilatation dans une barre, célérité des ondes P, bilan d'énergie volumique et vecteur de Poynting ;
- **Partie II — Mécanisme de génération d'un séisme** (Q9–Q23) : couche de solide en cisaillement sur un substrat rigide, modèle de frottement de Coulomb, limite quasi-statique, énergie élastique et travail des cisaillements, taux de restitution d'énergie surfacique $G$, tailles et seuils limites, stabilité de la fracture ;
- **Partie III — Propagation d'ondes sismiques** (Q24–Q34) : lois de Snell-Descartes à une interface solide-solide, angle d'incidence limite et onde évanescente, cône de Mach, principe de réfraction sismique (ondes D, R, H), distance de crossover, sismogramme de la vallée du Connecticut, configuration multicouche, couche de basse vitesse ;
- **Partie IV — Détection des ondes sismiques : principe du géophone** (Q35–Q49) : sismomètre mécanique (oscillateur amorti, fonction de transfert, régimes capteur de déplacement / vitesse / accélération), géophone à rail de Laplace (amortissement électromagnétique, facteur de qualité, capteur de vitesse), asservissement en force et correcteur PID (sismomètre large bande).

Les parties III et IV sont indépendantes des parties I et II. Données : granite, $E_{gr} \simeq 70$ GPa, $\rho_{gr} \simeq 2500$ kg·m⁻³.

## Partie I — Ondes mécaniques dans les solides

### Q1
#### Solution
Dans la loi de Hooke $\Delta L/L = \sigma/E$, le rapport des deux longueurs est sans dimension. Le module $E$ a donc la même unité que la contrainte $\sigma=F/S$.

$$[\sigma] = \frac{\mathrm{N}}{\mathrm{m}^2} = \mathrm{kg\cdot m^{-1}\cdot s^{-2}}$$

$$\boxed{\begin{aligned}
{[E]}&=\mathrm{Pa}\\
&=\mathrm{N\cdot m^{-2}}\\
&=\mathrm{kg\cdot m^{-1}\cdot s^{-2}}
\end{aligned}}$$

### Q2
#### Solution
Un matériau idéal parfaitement rigide ne se déforme pas ($\Delta L = 0$) quelle que soit la force finie appliquée : la loi de Hooke exige alors $E \to +\infty$.

$$\boxed{E \to +\infty \ \text{(rigidité parfaite)}}$$

### Q3
#### Solution
Au passage de l'onde, le plan initialement en $x$ est en $x + u(x,t)$ et celui en $x+dx$ en $x + dx + u(x+dx,t)$. Au premier ordre en $dx$, la longueur de la tranche devient

$$dx + u(x+dx,t) - u(x,t) = dx\left(1 + \frac{\partial u}{\partial x}\right)$$

soit, dans l'hypothèse des petites déformations $\left|\partial u/\partial x\right|\ll 1$,

$$\boxed{\frac{\Delta(dx)}{dx} = \frac{\partial u}{\partial x}}$$

### Q4
#### Solution
La contrainte (force surfacique) vaut $\sigma = E\,\partial u/\partial x$ (loi de Hooke locale, traction positive selon $+\vec{e_x}$), et $F(x,t) = S\,\sigma(x,t)$. Alors :

$$\frac{1}{S}\frac{\partial F}{\partial x} = \frac{\partial \sigma}{\partial x}$$

$$\boxed{\frac{1}{S}\frac{\partial F}{\partial x} = E\,\frac{\partial^2 u}{\partial x^2}}$$

### Q5
#### Solution
Principe fondamental de la dynamique appliqué à la tranche $[x, x+dx]$, de masse $\rho S\,dx$, soumise aux forces de traction $F(x+dx,t) - F(x,t)$ selon $\vec{e_x}$ :

$$\rho S\,dx\,\frac{\partial^2 u}{\partial t^2} = \frac{\partial F}{\partial x}\,dx = S E\,\frac{\partial^2 u}{\partial x^2}\,dx$$

$$\boxed{\begin{aligned}
\frac{\partial^2 u}{\partial x^2} - \frac{1}{c_p^2}\frac{\partial^2 u}{\partial t^2}&=0\\
c_p&=\sqrt{\frac{E}{\rho}}
\end{aligned}}$$

C'est l'**équation de d'Alembert** (équation des ondes unidimensionnelle).

### Q6
#### Solution
Pour le granite ($E = 70$ GPa, $\rho = 2500$ kg·m⁻³) :

$$c_p = \sqrt{\frac{70\times 10^{9}}{2500}} = \sqrt{2{,}8\times 10^{7}}\ \mathrm{m\cdot s^{-1}}$$

$$\boxed{c_p \approx 5{,}3\times 10^{3}\ \mathrm{m/s} \approx 5{,}3\ \mathrm{km/s}}$$

### Q7
#### Solution
Une onde est **longitudinale** lorsque le déplacement est parallèle à la direction de propagation, **transversale** lorsqu'il est perpendiculaire. Ici $\vec{u} = u\,\vec{e_x}$ et la propagation se fait selon $\vec{e_x}$ : c'est une **onde longitudinale** (onde de compression-dilatation, dite onde P).

### Q8
#### Solution
On multiplie l'équation (2) par $\partial u/\partial t$ et on utilise l'identité indiquée, ainsi que $c_p^2 = E/\rho$ :

$$\frac{\partial^2 u}{\partial x^2}\frac{\partial u}{\partial t} - \frac{\rho}{E}\frac{\partial^2 u}{\partial t^2}\frac{\partial u}{\partial t} = 0$$

En multipliant par $E$ et en reconnaissant des dérivées partielles de produits :

$$\boxed{\frac{\partial}{\partial t}\left[\frac{\rho}{2}\left(\frac{\partial u}{\partial t}\right)^{2} + \frac{E}{2}\left(\frac{\partial u}{\partial x}\right)^{2}\right] = E\,\frac{\partial}{\partial x}\left(\frac{\partial u}{\partial x}\frac{\partial u}{\partial t}\right)}$$

Identification : la vitesse locale est $\partial_t u$, d'où l'**énergie volumique cinétique** $\rho(\partial_t u)^2/2$. Pour $\varepsilon=\partial_x u$, le travail réversible de déformation par unité de volume donne l'**énergie volumique potentielle élastique** $\int_0^\varepsilon E\eta\,d\eta=E\varepsilon^2/2$.

Le bilan s'écrit $\partial_t e+\partial_x S_x=0$ pour la densité totale $e$. Le **vecteur de Poynting** est $\vec{S} = -E\,\frac{\partial u}{\partial x}\frac{\partial u}{\partial t}\,\vec{e_x}$.

Pour une onde progressive $u = f(x - c_p t)$, $\partial u/\partial t = -c_p\,\partial u/\partial x$, donc $S_x = E c_p (\partial u/\partial x)^2 \ge 0$ : l'énergie se propage de manière **unidirectionnelle** selon $+\vec{e_x}$.

## Partie II — Mécanisme de génération d'un séisme

**II.A — Étude d'une couche de solide soumise à un cisaillement**

### Q9
#### Solution
Bilan des forces selon $\vec{e_x}$ sur la tranche $[x, x+dx]$ (volume $hH\,dx$) : traction longitudinale nette $hH\,\frac{\partial \sigma}{\partial x}dx$ (avec $\sigma = E\,\partial u/\partial x$),
cisaillement au sommet $\tau_c H\,dx$ (selon $+\vec{e_x}$), frottement à l'interface $-\tau_f H\,dx$ ($\tau_f$ positif selon $-\vec{e_x}$).

Le modèle néglige le poids de la couche. En l'absence d'accélération verticale, les forces normales $-\sigma_N H\,dx\,\vec e_z$ et $+\sigma_R H\,dx\,\vec e_z$ se compensent, donc $\sigma_R=\sigma_N$. La résultante vaut

$$\boxed{\vec{F} = \left[hH\,\frac{\partial \sigma}{\partial x} + H(\tau_c - \tau_f)\right]dx\,\vec{e_x}}$$

### Q10
#### Solution
PFD sur la tranche, de masse $\rho hH\,dx$, avec $\sigma = E\,\partial u/\partial x$ :

$$\rho h\,\frac{\partial^2 u}{\partial t^2} = Eh\,\frac{\partial^2 u}{\partial x^2} + (\tau_c - \tau_f)$$

Après division par $Eh$ et avec $\rho/E = 1/c_p^2$ :

$$\frac{\partial^2 u}{\partial x^2} - \frac{1}{c_p^2}\frac{\partial^2 u}{\partial t^2} = -\frac{1}{Eh}(\tau_c - \tau_f)$$

$$\boxed{A = \frac{1}{Eh}}$$

### Q11
#### Solution
En multipliant (4) par $\partial u/\partial t$ et en reprenant la démarche de Q8, il vient :

$$\frac{\partial}{\partial t}\left[\frac{\rho}{2}\left(\frac{\partial u}{\partial t}\right)^{2} + \frac{E}{2}\left(\frac{\partial u}{\partial x}\right)^{2}\right] = E\frac{\partial}{\partial x}\left(\frac{\partial u}{\partial x}\frac{\partial u}{\partial t}\right) + \frac{\tau_c - \tau_f}{h}\frac{\partial u}{\partial t}$$

Les nouveaux termes sont la **puissance volumique des cisaillements** : $\frac{\tau_c}{h}\frac{\partial u}{\partial t}$ (terme moteur, apporté par le cisaillement appliqué au sommet) et $-\frac{\tau_f}{h}\frac{\partial u}{\partial t}$ (terme résistant). Par unité de surface, la puissance mécanique du frottement vaut $-\tau_f\,\partial_t u\le 0$. Son opposé $\tau_f\,\partial_t u$ est la puissance dissipée en chaleur à l'interface.

**II.B — Premier modèle quasi-statique de fracture**

### Q12
#### Solution
Avec $x = \ell\tilde{x}$, $t = T\tilde{t}$, $u = u_0\tilde{u}$, $\tau = \tau_0\tilde{\tau}$, l'équation (4) devient :

$$\frac{\ell^2}{T^2 c_p^2}\frac{\partial^2 \tilde{u}}{\partial \tilde{t}^2} = \frac{\partial^2 \tilde{u}}{\partial \tilde{x}^2} + \frac{\tau_0\ell^2}{u_0 E h}(\tilde{\tau}_c - \tilde{\tau}_f)$$

En régime quasi-statique, $\ell/T \ll c_p$ donc $\frac{\ell^2}{T^2 c_p^2} \ll 1$ et le terme d'accélération est négligé :

$$\boxed{\begin{aligned}
\frac{\partial^2 \tilde{u}}{\partial \tilde{x}^2}&=-K\,(\tilde{\tau}_c - \tilde{\tau}_f)\\
K&=\frac{\tau_0\ell^2}{u_0 E h}
\end{aligned}}$$

### Q13
#### Solution
On réécrit $K = \dfrac{\tau_0 \ell}{Eh\,u_0/\ell}$ : au numérateur, la **force de cisaillement** appliquée (par unité de largeur, $\tau_0$ fois la longueur $\ell$ de la zone sollicitée) ; au dénominateur, la **force de rappel élastique** ($\sigma h = E\frac{u_0}{\ell}h$). Ainsi :

$$\boxed{K = \frac{F_{\text{cisaillement}}}{F_{\text{rappel élastique}}}}$$

### Q14
#### Solution
La réaction du substrat est $-\tau_f\,\vec e_x$ par unité de surface. En glissement, elle s'oppose à la vitesse $\partial_t u\,\vec e_x$ et sa norme vaut $f\sigma_R=f\sigma_N$ d'après Q9. Ainsi

$$\boxed{\tau_f=\tau_r\,\operatorname{sgn}(\partial_t u)}$$

Pour le glissement vers $+x$ représenté sur la figure 4, on a donc $\tau_f=\tau_r=f\sigma_N$.

### Q15
#### Solution
L'adhérence au substrat fixe impose $\partial_t u=0$. Dans la zone qui n'a jamais glissé depuis l'état non déformé, on en déduit $u(x,t)=0$. La courbure y est nulle, donc (7) donne

$$\boxed{\tau_f=Eh\,\partial_x^2 u+\tau_c=\tau_c.}$$

Avec un unique seuil de Coulomb, l'adhérence exigerait $|\tau_c|\le\tau_r$. Pour la suite, le profil de la figure 6 suppose $\tau_c>\tau_r$ et des bords bloqués. Ce modèle de fracture suppose donc que les microcontacts intacts résistent à un cisaillement supérieur au frottement résiduel $\tau_r$ de la zone rompue.

### Q16
#### Solution
Régime quasi-statique, $\tau_c$ uniforme, zone déjà glissée $[ -\ell_g, \ell_g ]$ où $\tau_f = \tau_r$. L'équation (7) donne $\frac{\partial^2 u}{\partial x^2} = \frac{\tau_f - \tau_c}{Eh}$. Dans la zone glissée :

$$\frac{\partial^2 u}{\partial x^2} = -\frac{\tau_c - \tau_r}{Eh}$$

Par symétrie $\frac{\partial u}{\partial x}(0) = 0$, et $u$ est nul hors de la zone (Q15), d'où, par continuité en $x = \pm\ell_g$ :

$$\boxed{u(x) = \frac{(\tau_c - \tau_r)(\ell_g^2 - x^2)}{2Eh} \, (|x| \le \ell_g)}$$

$$\boxed{u(x) = 0 \quad (|x| > \ell_g)}$$

Profil parabolique (figure 6), avec le glissement maximal $u(0) = \frac{(\tau_c-\tau_r)\ell_g^2}{2Eh}$.

### Q17
#### Solution
L'énergie potentielle élastique volumique est $\frac{1}{2}E(\partial u/\partial x)^2$ (Q8). Pour la couche (volume $hH\,dx$ par tranche) :

$$E_e = \frac{1}{2}EhH\int_{-\ell_g}^{\ell_g}\left[\frac{(\tau_c-\tau_r)x}{Eh}\right]^2 dx$$

$$\boxed{E_e = \frac{H(\tau_c-\tau_r)^2\ell_g^3}{3Eh}}$$

En l'absence de glissement ($u = 0$ partout), $E_e = 0$ : la zone de glissement correspond à un **gain** d'énergie élastique stockée dans la couche (le travail des cisaillements se répartit entre ce stockage et la dissipation à l'interface).

### Q18
#### Solution
Pour un glissement monotone vers $+x$, les travaux par unité de surface sont $\tau_c u$ sur la face supérieure et $-\tau_r u$ sur la face inférieure. Seule la zone glissée contribue. Avec l'origine de la figure 6, on obtient

$$\begin{aligned}
W_{cis}&=H(\tau_c-\tau_r)\int_{-\ell_g}^{\ell_g}u(x)\,dx\\
&=\frac{H(\tau_c-\tau_r)^2}{2Eh}\int_{-\ell_g}^{\ell_g}(\ell_g^2-x^2)\,dx.
\end{aligned}$$

$$\boxed{W_{cis} = \frac{2H(\tau_c-\tau_r)^2\ell_g^3}{3Eh} = 2E_e}$$

### Q19
#### Solution
En posant $L_g = 2\ell_g$, $W_{cis} = \frac{H(\tau_c-\tau_r)^2}{12Eh}L_g^3$ et $E_e = W_{cis}/2$, donc :

$$\frac{dW_{cis}}{d(2\ell_g)} = \frac{H(\tau_c-\tau_r)^2\ell_g^2}{Eh}$$

$$\frac{dE_e}{d(2\ell_g)} = \frac{H(\tau_c-\tau_r)^2\ell_g^2}{2Eh}$$

Le travail des cisaillements croît **deux fois plus vite** que l'énergie élastique stockée : il apparaît un surplus d'énergie disponible à l'interface.

### Q20
#### Solution
Par définition :

$$\boxed{\begin{aligned}
G(2\ell_g)&=\frac{1}{H}\frac{d(W_{cis} - E_e)}{d(2\ell_g)}\\
&=\frac{(\tau_c-\tau_r)^2\ell_g^2}{2Eh}\\
&=\frac{(\tau_c-\tau_r)^2(2\ell_g)^2}{8Eh}
\end{aligned}}$$

Cette énergie accumulée est disponible au niveau de l'interface pour **rompre les micro-contacts** (énergie de fracture) et chauffer l'interface.

### Q21
#### Solution
La zone glissante progresse si l'énergie restituée couvre le coût de fracture des micro-contacts :

$$\boxed{G(2\ell_g) \ge G_c}$$

### Q22
#### Solution
$G(2\ell_g) = \frac{(\tau_c-\tau_r)^2(2\ell_g)^2}{8Eh}$ ; l'égalité $G = G_c$ donne, à $\tau_c>\tau_r$ fixée, la taille limite stable :

$$\boxed{L_c = \frac{2\sqrt{2EhG_c}}{\tau_c - \tau_r}}$$

et, à $2\ell_g$ fixée, le seuil de contrainte au-delà duquel l'interface est déstabilisée :

$$\boxed{\tau_{c\,lim} = \tau_r + \frac{\sqrt{2EhG_c}}{\ell_g}}$$

### Q23
#### Solution
$$\frac{dG}{d(2\ell_g)} = \frac{(\tau_c-\tau_r)^2\,(2\ell_g)}{4Eh} > 0$$

$G$ croît avec la taille de la zone : la croissance est **instable** (une fois $G > G_c$, l'écart se creuse tout seul). Si $G(2\ell_g) > G_c$, la zone glissante s'étend spontanément : c'est la fracture instable (séisme). Pour une surface rompue $dS=2H\,d\ell_g$, il reste l'énergie $(G-G_c)\,dS$ après rupture des microcontacts. En l'absence d'autres pertes, ce surplus alimente l'**énergie cinétique** de la couche. La densité $\rho(\partial_t u)^2/2$ augmente là où la couche se met en mouvement. Cette accélération marque la sortie du régime quasi-statique, qui ne permet pas de calculer la vitesse de rupture.

## Partie III — Propagation d'ondes sismiques

**III.A — Loi de Snell-Descartes pour des ondes sismiques à une interface**

### Q24
#### Solution
Le **plan d'incidence** est le plan contenant le vecteur d'onde incident et la normale à l'interface : ici le plan $(O, \vec{e_x}, \vec{e_z})$. **Première loi de Descartes** : les rayons incident, réfléchi et transmis appartiennent au plan d'incidence.

L'égalité des composantes tangentielles (continuité de la phase à l'interface $z=0$, pour tout $x$ et tout $t$) s'écrit $k_{ix} = k_{rx} = k_{tx} = k_x$.

Pour la réflexion, $k_r = k_i = \omega/c_{p1}$ et $k_{rx} = k_r\sin r = k_x$ donnent $r = i_1$.

Pour la transmission, $k_t\sin i_2 = k_x$ avec $k_t = \omega/c_{p2}$ :

$$\frac{\sin i_1}{c_{p1}} = \frac{\sin i_2}{c_{p2}} \quad \text{(seconde loi de Snell-Descartes)}$$

$$\boxed{k_x = \frac{\omega}{c_{p1}}\sin i_1}$$

### Q25
#### Solution
Avec $c_{p1} < c_{p2}$, $\sin i_2 = \frac{c_{p2}}{c_{p1}}\sin i_1$ atteint 1 pour l'angle d'incidence limite :

$$\boxed{\begin{aligned}
\sin i_\ell&=\frac{c_{p1}}{c_{p2}}\\
i_\ell&=\arcsin\frac{c_{p1}}{c_{p2}}
\end{aligned}}$$

### Q26
#### Solution
Onde réfléchie ($k_{rz} = -k_{iz} = -\frac{\omega}{c_{p1}}\cos i_1$) :

$$\boxed{\vec{k_r} = \frac{\omega}{c_{p1}}\left(\sin i_1\,\vec{e_x} - \cos i_1\,\vec{e_z}\right)}$$

Pour $i_1>i_\ell$, la relation de dispersion donne

$$\begin{aligned}
k_{tz}^2&=\frac{\omega^2}{c_{p2}^2}-k_x^2\\
&=-\frac{\omega^2}{c_{p2}^2}\frac{\sin^2 i_1-\sin^2 i_\ell}{\sin^2 i_\ell}<0.
\end{aligned}$$

Le facteur spatial $e^{-j k_{tz}z}$ doit décroître pour $z>0$. On retient donc la racine de partie imaginaire négative,

$$\boxed{k_{tz}=-\frac{j}{\delta}}$$

où la profondeur de pénétration est une longueur,

$$\boxed{\delta=\frac{c_{p2}\sin i_\ell}{\omega\sqrt{\sin^2 i_1-\sin^2 i_\ell}}.}$$

L'onde transmise s'écrit alors :

$$\vec{u_t}(M,t) = U_{t0}\,e^{-z/\delta}\,e^{j(\omega t - k_x x)}\,\vec{e_x}$$

C'est une **onde évanescente (inhomogène)** : polarisée selon $\vec{e_x}$, d'amplitude décroissant exponentiellement avec $z$ (profondeur de pénétration $\delta$), se propageant parallèlement à l'interface selon $+\vec{e_x}$ à la vitesse de phase :

$$\boxed{v_\varphi = \frac{\omega}{k_x} = \frac{c_{p1}}{\sin i_1} <c_{p2}}$$

### Q27
#### Solution
À l'incidence limite, la perturbation de l'interface se déplace à $v = c_{p1}/\sin i_\ell = c_{p2} > c_{p1}$. En une durée $dt$, elle avance de $v\,dt$ et émet une ondelette circulaire de rayon $c_{p1}\,dt$ ; le front de Mach est la tangente à ces cercles (figure 9), donc :

$$\boxed{\begin{aligned}
\sin\theta_c&=\frac{c_{p1}\,dt}{v\,dt}\\
&=\frac{c_{p1}}{c_{p2}}\\
&=\sin i_\ell
\end{aligned}}$$

Sur le schéma, le triangle rectangle (hypoténuse $v\,dt$, côté opposé $c_{p1}\,dt$) montre que la normale au cône de Mach — direction de l'onde ré-émise — fait avec la normale à l'interface le même angle que le front avec l'interface, soit $\theta_c = i_\ell$.

**III.B — Principe de réfraction sismique**

### Q28
#### Solution
L'onde directe D se propage le long de la surface ($z = 0$) à la célérité $c_1$, sur la distance $x$ :

$$\boxed{T_D(x) = \frac{x}{c_1}}$$

### Q29
#### Solution
L'onde réfléchie R parcourt deux fois la distance $\sqrt{h^2 + (x/2)^2}$ (trajet symétrique par rapport au point milieu) :

$$\boxed{T_R(x) = \frac{\sqrt{x^2 + 4h^2}}{c_1}}$$

On a $T_R(0)=2h/c_1$. Quand $x\to\infty$, $T_R(x)-x/c_1=4h^2/[c_1(\sqrt{x^2+4h^2}+x)]\to0$. La droite de l'onde directe est donc asymptote à la courbe de l'onde réfléchie.

### Q30
#### Solution
À l'incidence limite $i_\ell$ (avec $\sin i_\ell = c_1/c_2$), le rayon transmis longe l'interface à la vitesse $c_2$ (onde de tête) : descente et remontée à l'angle $i_\ell$, segment horizontal le long de l'interface. Le rayon peut atteindre le récepteur s'il existe, c'est-à-dire si $x \ge 2h\tan i_\ell$. Durée :

$$T_H(x) = \frac{x - 2h\tan i_\ell}{c_2} + \frac{2h}{c_1\cos i_\ell}$$

$$\boxed{\begin{aligned}
T_H(x)&=\frac{x}{c_2} + \tau_1\\
\tau_1&=\frac{2h\cos i_\ell}{c_1}\\
&=\frac{2h}{c_1}\sqrt{1 - \frac{c_1^2}{c_2^2}}
\end{aligned}}$$

Condition d'existence :

$$\boxed{x \ge 2h\tan i_\ell = \frac{2hc_1}{\sqrt{c_2^2 - c_1^2}}}$$

### Q31
#### Solution
Allures : $T_D$ droite de pente $1/c_1$ passant par l'origine ; $T_R$ hyperbole, valeur $\frac{2h}{c_1}$ en $x=0$, asymptote $\frac{x}{c_1}$ ;
$T_H$ demi-droite de pente $1/c_2 < 1/c_1$, ordonnée à l'origine extrapolée $\tau_1$.

Distance de crossover $x_d$ où $T_H = T_D$ :

$$\boxed{x_d = \frac{\tau_1}{\frac{1}{c_1} - \frac{1}{c_2}} = 2h\sqrt{\frac{c_2 + c_1}{c_2 - c_1}}}$$

La branche H commence en $P$ d'abscisse $x_e=2h\tan i_\ell$. Elle y est tangente à R puisque $T_H(x_e)=T_R(x_e)$ et $T_R'(x_e)=1/c_2$. Elle coupe D en $C$ d'abscisse $x_d>x_e$.

```text
T ↑                                       R   D
  │                                       ... /
  │                                    ... ///
  │                                 ...  //
  │                              ...  ///
  │                           ...   //          H
  │                        ...   ///       +++++
  │                     ...    //   +++++++
  │                 ....     /C+++++
  │             ....   ++++++/
  │          ... ++++++   ///
  │    ...P++++++       //
  │....              ///
  │               ///
  │             //
  │          ///
  │        //
  │     ///
  │   //
  │ //
  O──────────────────────────────────────────────→ x
```

Au-delà de $x_d$, l'onde réfractée H est détectée la première. La courbe des premiers temps d'arrivée est une **courbe brisée** à deux segments de droite (D puis H) ; seules l'onde directe et l'onde réfractée (de tête) y participent — l'onde réfléchie arrive toujours après l'onde directe.

### Q32
#### Solution
Sur la figure 11, le temps $t$ est en abscisse et la distance $x$ croît vers le bas. On lit approximativement les premières arrivées suivantes.

$$\begin{array}{c|rrrrr}
x\ (\mathrm{m})&5&14&20&26&38\\
t\ (\mathrm{ms})&11&29&40&42&46
\end{array}$$

Les flèches suivent deux branches presque rectilignes. La seconde est plus raide sur ce tracé de $x$ en fonction de $t$, donc plus rapide, comme prévu pour le passage de D à H en Q31. La première droite passe approximativement par l'origine. Les pentes $\Delta x/\Delta t$ donnent

$$\begin{aligned}
c_1&\simeq\frac{20}{40\times10^{-3}}\ \mathrm{m/s}\simeq 500\ \mathrm{m/s},\\
c_2&\simeq\frac{38-20}{(46-40)\times10^{-3}}\ \mathrm{m/s}\simeq 3\,000\ \mathrm{m/s}.
\end{aligned}$$

Les droites se coupent vers $\boxed{x_d\simeq 20\ \mathrm{m}}$ à $t_d\simeq40\ \mathrm{ms}$. En extrapolant la seconde branche jusqu'à $x=0$, on trouve

$$\begin{aligned}
\tau_1&\simeq t_d-x_d/c_2\simeq 33\ \mathrm{ms},\\
h&=\frac{\tau_1 c_1}{2\sqrt{1-(c_1/c_2)^2}}\simeq\boxed{8{,}5\ \mathrm{m}}.
\end{aligned}$$

L'estimation de $c_2$ est la moins précise car l'écart lu n'est que de $6\ \mathrm{ms}$. À vitesses fixées, $x_d$ croît proportionnellement à $h$. Il faut donc disposer de récepteurs assez éloignés pour dépasser $x_d$. La divergence des ondes et l'absorption réduisent aussi le signal, qui peut devenir indiscernable du bruit.

### Q33
#### Solution
Outre l'onde directe D et les réflexions sur 1/2 et 2/3, il existe deux ondes de tête, H12 le long de 1/2 et H23 le long de 2/3. Pour H23, on note $i_2=i_\ell(2/3)$ l'angle dans la deuxième couche. La réfraction est rasante dans le troisième milieu. La loi de Snell-Descartes aux deux interfaces donne

$$\frac{\sin\theta_1}{c_1}=\frac{\sin i_2}{c_2}=\frac{1}{c_3}.$$

$$\boxed{\begin{aligned}
\sin\theta_1&=\frac{c_1}{c_3}\\
\theta_1&=\arcsin\frac{c_1}{c_3}
\end{aligned}}$$

Les traversées obliques aller et retour occupent la distance horizontale $a=2(h_1\tan\theta_1+h_2\tan i_2)$. Pour $x\ge a$, le segment restant a pour longueur $x-a$, donc

$$T_{H,23}(x)=\frac{2h_1}{c_1\cos\theta_1}+\frac{2h_2}{c_2\cos i_2}+\frac{x-a}{c_3}.$$

En utilisant $\sin\theta_1=c_1/c_3$ et $\sin i_2=c_2/c_3$, il vient

$$\boxed{T_{H,23}(x) = \frac{x}{c_3} + \frac{2h_1\cos\theta_1}{c_1} + \frac{2h_2\cos i_\ell(2/3)}{c_2}}$$

Pour H12, la Q30 s'applique avec $h=h_1$. Le tracé suivant montre le cas où chaque branche arrive la première sur un intervalle. Les symboles `/`, `+` et `o` représentent respectivement D, H12 et H23. Les deux changements de pente des premières arrivées sont marqués par A et B.

```text
T ↑
  │                          //             +++      oooo
  │                         /             ++   oooooo
  │                        /           +++ooooo
  │                      //         ++Booo
  │                     /      ooooo++
  │                    /  ooooo+++
  │                  /oooo  +++
  │            ooooo/     ++
  │                /   +++
  │              // +++
  │             / ++
  │            A++
  │         +++
  │       ++/
  │    +++ /
  │      //
  │     /
  │    /
  │  //
  │ /
  O─────────────────────────────────────────────────────→ x
```

L'enveloppe inférieure donne les premières arrivées. Les pentes $1/c_1$, $1/c_2$ et $1/c_3$ donnent les vitesses. L'ordonnée extrapolée de H12 fournit $h_1$ par Q30. Celle de H23 permet ensuite d'isoler $h_2$ dans la formule précédente. Si le croisement D–H12 ne précède pas le croisement H12–H23, la branche H12 n'apparaît pas sur l'enveloppe. Une couche intermédiaire trop mince peut donc échapper à cette mesure.

### Q34
#### Solution
Avec $c_2<c_1<c_3$, l'égalité $\sin i_\ell(1/2)=c_1/c_2$ est impossible. Il n'y a donc **pas d'onde de tête sur 1/2**. Le rayon transmis dans la couche lente se rapproche de la normale.

À l'interface 2/3, l'incidence est critique pour $\sin\theta_1=c_1/c_3$, d'après Q33. En dessous de ce seuil il y a transmission dans le milieu 3, au seuil il existe une onde H23, et au-dessus il y a réflexion totale dans le modèle du sujet. L'onde directe et les réflexions restent possibles.

Les premières arrivées passent de D à H23. Leurs pentes donnent $c_1$ et $c_3$, mais le retard de H23 dépend à la fois de $c_2$, $h_1$ et $h_2$. **La couche lente est invisible sur la courbe des premières arrivées** au sens où aucune branche ne donne sa vitesse. Les seules premières arrivées ne permettent donc pas de reconstituer les trois milieux.

## Partie IV — Détection des ondes sismiques : principe du géophone

**IV.A — Sismomètre mécanique** (mouvements unidirectionnels selon l'axe vertical $(Oz)$, $\vec{e_z}$ vertical ascendant)

### Q35
#### Solution
L'axe $Oz$ est dirigé vers le haut (figure 12). Le point d'attache est à l'altitude $L$, donc la longueur du ressort au repos est $L-z_{eq}$. La tension équilibre le poids,

$$k(L-z_{eq}-\ell_0)-mg=0.$$

$$\boxed{z_{eq}=L-\ell_0-\frac{mg}{k}}$$

### Q36
#### Solution
Dans le référentiel terrestre supposé galiléen, les altitudes de la masse et du point d'attache sont $z_{eq}+z_m$ et $L+x$. Le déplacement relatif est $z=z_m-x$. En projetant le PFD sur $Oz$ puis en utilisant Q35, on obtient

$$\begin{aligned}
m\ddot z_m&=-mg+k(L+x-z_{eq}-z_m-\ell_0)-\alpha(\dot z_m-\dot x)\\
&=-k(z_m-x)-\alpha(\dot z_m-\dot x).
\end{aligned}$$

En remplaçant $z_m$ par $x+z$, on en déduit

$$\boxed{m\ddot{z} + \alpha\dot{z} + kz = -m\ddot{x}}$$

Le terme source $-m\ddot{x}$ est la **force d'inertie d'entraînement** $\vec{f}_{ie} = -m\ddot{x}\,\vec{e_z}$.

### Q37
#### Solution
En notation complexe ($x = \mathrm{Re}(Xe^{j\omega t})$, $z = \mathrm{Re}(Ze^{j\omega t})$) :

$$(-m\omega^2 + j\alpha\omega + k)Z = m\omega^2 X$$

$$\boxed{H_{dm} = \frac{Z}{X} = \frac{(\omega/\omega_0)^2}{1 - (\omega/\omega_0)^2 + j\,\dfrac{\omega/\omega_0}{Q}}}$$

Pour $Q=1/\sqrt{2}$, en posant $y=\omega/\omega_0$, on obtient

$$|H_{dm}|=\frac{y^2}{\sqrt{(1-y^2)^2+2y^2}}=\frac{y^2}{\sqrt{1+y^4}}.$$

Le module croît sans pic et vaut $1/\sqrt{2}$ à $\omega_0$ (environ $-3$ dB). Les asymptotes se coupent à $0$ dB.

```text
Gain (dB)
  0 │           ┌──────────────
    │          /
    │         /  +40 dB/décade
    │        /
    └───────────┬─────────────→ log(ω/ω₀)
                0
```

- À basse fréquence, $H_{dm}\simeq y^2$ donne $z\simeq-\ddot x/\omega_0^2$. C'est un **accéléromètre**.
- Près de $\omega_0$, si $|1-y^2|\ll y/Q$, alors $H_{dm}\simeq-jQy$, soit $z\simeq-(Q/\omega_0)\dot x$. La mesure de **vitesse** est locale en fréquence.
- À haute fréquence, $H_{dm}\to-1$ et $z\simeq-x$. On mesure le **déplacement** du bâti en opposition de phase.

### Q38
#### Solution
À très basse fréquence ($\omega \ll \omega_0$ et $\alpha\omega\ll k$), l'équation du mouvement se réduit à $kz \approx -m\ddot{x}$ :

$$z \approx -\frac{\ddot{x}}{\omega_0^2}$$

Avec une résolution $\Delta z$ sur la mesure de $z$, l'accélération minimale résoluble est :

$$\boxed{|\ddot{x}|_{min} = \omega_0^2\,\Delta z = \frac{k}{m}\Delta z}$$

Pour optimiser (minimiser ce seuil) : diminuer la pulsation propre $\omega_0$, donc choisir une **raideur $k$ faible et une masse $m$ grande**, en gardant ces deux inégalités dans la bande de mesure.

**IV.B — Fonctionnement du géophone** (modèle du rail de Laplace, $\vec{B_0} = B_0\vec{e_x}$, $\sigma = \ell B_0$)

### Q39
#### Solution
Sur la figure 15, le sens de $i$ fixe la normale au circuit selon $+\vec e_x$. Seul le déplacement relatif de la barre modifie l'aire du circuit, de $\ell z$ par rapport à l'équilibre. Le flux vaut donc $\Phi=\Phi_0+\sigma z$. Par **induction électromagnétique**, la loi de Faraday donne

$$e=-\frac{d\Phi}{dt}=-\sigma\dot z.$$

Cette force électromotrice engendre un courant dans le circuit fermé.

### Q40
#### Solution
Sur la barre, le courant positif circule selon $-\vec e_y$. La force de Laplace vaut $i(-\ell\vec e_y)\times B_0\vec e_x=\sigma i\,\vec e_z$. En négligeant l'inductance propre, les deux équations sont

$$\begin{aligned}
m\ddot z+\alpha\dot z+kz&=-m\ddot x+\sigma i,\\
Ri&=e=-\sigma\dot z.
\end{aligned}$$

En éliminant $i$, on retrouve une force $-(\sigma^2/R)\dot z$ opposée au mouvement relatif, en accord avec la loi de Lenz. Ainsi

$$\boxed{\begin{aligned}
m\ddot{z} + \alpha'\dot{z} + kz&=-m\ddot{x}\\
\alpha'&=\alpha + \frac{\sigma^2}{R}
\end{aligned}}$$

Le rail de Laplace ajoute un **amortissement visqueux électromagnétique** $\sigma^2/R$.

### Q41
#### Solution
En identifiant le coefficient de $\dot z$ après division par $m$, on trouve

$$\boxed{\widetilde Q=\frac{m\omega_0}{\alpha'}=\frac{m\omega_0}{\alpha+\sigma^2/R}}.$$

Le régime critique correspond à une racine double de $ms^2+\alpha's+k=0$. Il faut donc $\alpha'^2=4mk$, soit $\alpha'=2m\omega_0$ et $\widetilde Q=1/2$. La résistance à choisir est

$$\boxed{R_c=\frac{\sigma^2}{2m\omega_0-\alpha}}.$$

Une résistance positive finie exige $\alpha<2m\omega_0$. Si l'amortissement mécanique est déjà critique, il faut ouvrir le circuit. S'il est supérieur, la résistance ne peut que l'augmenter.

**Protocole.** Écarter la barre et la lâcher sans vitesse initiale, bâti fixe. Partir d'une grande résistance et la diminuer jusqu'à la disparition des oscillations. On obtient ainsi le retour le plus rapide à l'équilibre sans dépassement, ce qui évite que les oscillations propres masquent la secousse suivante.

### Q42
#### Solution
La tension mesurée est $Ri=e$, donc $E=-\sigma j\omega Z$. En reprenant Q37 avec $\widetilde Q$ à la place de $Q$ et $y=\omega/\omega_0$, on trouve

$$\boxed{H_{de}=\frac{E}{X}=\frac{-j\sigma\omega_0 y^3}{1-y^2+jy/\widetilde Q}}.$$

À haute fréquence, $Z/X\to-1$. Ainsi $E\simeq\sigma j\omega X$, soit

$$\boxed{e(t)\simeq\sigma\dot x(t)}.$$

Le géophone est alors un **capteur de vitesse**. Le rapport $E/(j\omega X)$ est passe-haut. Aux basses fréquences, $|H_{de}|$ décroît comme $\omega^3$ quand $\omega$ tend vers zéro.

Pour une mesure fidèle, il faut que le terme en $y^2$ domine à la fois $1$ et $y/\widetilde Q$. Les grands déplacements risquent de dépasser la course utile ou le domaine linéaire du ressort. À très haute fréquence, le modèle suppose encore l'inductance négligeable.

**IV.C — Géophone asservi en force**

### Q43
#### Solution
Dans la seconde barre, le courant positif $I$ circule selon $+\vec e_y$ (figure 16). La force supplémentaire est donc $I\ell\vec e_y\times B_0\vec e_x=-\sigma I\,\vec e_z$. Les deux barres étant solidaires, Q40 devient

$$\boxed{m\ddot z+\alpha'\dot z+kz=-m\ddot x-\sigma I}.$$

### Q44
#### Solution
Les trois cases de la figure 17 correspondent à

$$\begin{aligned}
Z\longrightarrow E&:\quad -\sigma j\omega,\\
E\longrightarrow I&:\quad -H(j\omega),\\
I\longrightarrow F&:\quad -\sigma.
\end{aligned}$$

La figure représente la mécanique par un sommateur. Pour additionner deux forces, il faut multiplier l'accélération $-\omega^2 X$ par $-m$. La somme donne $D Z$, avec $D=k-m\omega^2+j\alpha'\omega$. En explicitant ces conversions, on obtient la boucle suivante.

```text
                ┌───── F ←──── [−σ] ←───────────────────┐
                ↓                                       │
−ω²X → [−m] → ( + ) → [1/D] → Z → [−σjω] → E → [−H] → I ┘
```

### Q45
#### Solution
En boucle fermée, $I=-H(j\omega)E=\sigma j\omega H(j\omega)Z$. Avec $F=-\sigma I$, on obtient

$$(k - m\omega^2 + j\alpha'\omega)Z = m\omega^2 X - \sigma^2 j\omega H(j\omega)Z$$

$$\boxed{H_d = \frac{Z}{X} = \frac{m\omega^2}{k - m\omega^2 + j\alpha'\omega + \sigma^2 j\omega H(j\omega)}}$$

### Q46
#### Solution
Si $H(j\omega) = g_1$ (gain pur positif), le terme $\sigma^2 j\omega g_1$ s'ajoute au frottement visqueux :

$$\alpha_{eff} = \alpha' + g_1\sigma^2$$

La pulsation propre $\omega_0$ est inchangée. Le facteur de qualité $m\omega_0/\alpha_{eff}$ **diminue**. L'amortissement accru atténue un éventuel pic de résonance et peut le supprimer.

### Q47
#### Solution
Si $H(j\omega) = \frac{g_2}{j\omega}$, alors $\sigma^2 j\omega H = g_2\sigma^2$ : terme constant, équivalent à une raideur ajoutée. Nouvelle pulsation propre :

$$\boxed{\omega_0'^2 = \omega_0^2 + \frac{g_2\sigma^2}{m}}$$

Avantage : ce correcteur (intégrateur) **augmente la pulsation propre** — rétroaction en force de rappel qui contrôle la fréquence propre et maintient la barre quasi immobile sur une large plage. Nouvelle fonction de transfert :

$$H_d = \frac{m\omega^2}{k + g_2\sigma^2 - m\omega^2 + j\alpha'\omega}$$

Force appliquée par le second rail : $F = -\sigma I = \sigma H E = -g_2\sigma^2 Z = -g_2\sigma^2 H_d X$. En basse fréquence, $H_d \approx \frac{m\omega^2}{k+g_2\sigma^2}$, donc en temporel :

$$f \approx \frac{g_2\sigma^2}{k + g_2\sigma^2}\,m\ddot{x}$$

qui tend vers $m\ddot{x}$ quand $g_2\sigma^2 \gg k$ : en limite basse fréquence, la force de réaction **compense la force d'inertie d'entraînement** $(-m\ddot{x})$, le déplacement relatif reste très faible — c'est l'utilité de la correction. Si l'on mesure la tension $u$ aux bornes d'une résistance $r$ en série avec le second rail ($u = rI = -r f/\sigma \simeq -(rm/\sigma)\ddot x$ dans cette limite), on obtient un **accéléromètre**.

### Q48
#### Solution
Pour contrôler à la fois la pulsation propre (terme en raideur) et le facteur de qualité (terme en amortissement), il faut un correcteur de la forme :

$$\boxed{H(j\omega) = g_1 + \frac{g_2}{j\omega}}$$

Le dénominateur de Q45 devient $k+g_2\sigma^2-m\omega^2+j\omega(\alpha'+g_1\sigma^2)$. On choisit d'abord $g_2\sigma^2\gg k$ pour que la force de retour compense presque $-m\ddot x$ à basse fréquence (Q47). On impose ensuite l'amortissement critique $\alpha'+g_1\sigma^2=2m\omega_0'$ (Q41), soit

$$\boxed{\begin{aligned}
g_2&=\frac{m(\omega_0'^2-\omega_0^2)}{\sigma^2},\\
g_1&=\frac{2m\omega_0'-\alpha'}{\sigma^2}.
\end{aligned}}$$

On prend donc $\omega_0'\gg\omega_0$ et $2m\omega_0'>\alpha'$ pour avoir des gains positifs. La compensation est approchée dans la bande $\omega\ll\omega_0'$.

### Q49
#### Solution
En posant $s=j\omega$ dans Q45 avec $H=g_1+g_2/s+g_3/s^2$, on obtient

$$\begin{aligned}
H_v&=\frac{H_d}{s}\\
&=\frac{-ms^2}{ms^3+(\alpha'+\sigma^2g_1)s^2+(k+\sigma^2g_2)s+\sigma^2g_3}.
\end{aligned}$$

On divise par $\sigma^2g_3$ et on remplace $s$ par $j\omega$. On retrouve (13),

$$\boxed{H_v=\frac{\omega^2/\omega_{02}^3}
{1+j\dfrac{\omega}{Q'\omega_{01}}-\dfrac{\omega^2}{\omega_{01}^2}-j\dfrac{\omega^3}{\omega_{02}^3}}}$$

avec, par identification,

$$\boxed{\begin{aligned}
\omega_{02}&=\left(\frac{\sigma^2g_3}{m}\right)^{1/3},\\
\frac{1}{\omega_{01}^2}&=\frac{\omega_0}{\widetilde Q\,\omega_{02}^3}+\frac{g_1}{g_3},\\
\frac{1}{Q'\omega_{01}}&=\frac{\omega_0^2}{\omega_{02}^3}+\frac{g_2}{g_3}.
\end{aligned}}$$

Le premier rail reste fermé sur $R$, d'où le facteur $\widetilde Q$ de Q41. Si $Q$ désigne comme en Q37 le facteur mécanique seul, on doit écrire

$$\frac{1}{\omega_{01}^2}=\frac{\omega_0}{Q\,\omega_{02}^3}+\frac{g_1+1/R}{g_3}.$$

La forme ne faisant intervenir que $Q,\omega_0,\omega_{02},g_1,g_3$ suppose donc que $Q$ inclut l'amortissement électrique ou que celui-ci est négligeable.

Pour $\omega_{02}\gg\omega_{01}$ et $Q'$ de l'ordre de l'unité, les termes dominants du dénominateur sont successivement le terme constant, le terme quadratique et le terme cubique. Les deux derniers ont même module à $\omega_h=\omega_{02}^3/\omega_{01}^2\gg\omega_{02}$. Ainsi

$$|H_v|\simeq\begin{cases}
\omega^2/\omega_{02}^3 & \omega\ll\omega_{01},\\
\omega_{01}^2/\omega_{02}^3 & \omega_{01}\ll\omega\ll\omega_h,\\
1/\omega & \omega\gg\omega_h.
\end{cases}$$

```text
Gain (dB, référence 1 s)
  ↑
  │             ┌───────────────────────┐
  │            /                         \
  │           /                            \
  │  +40 dB/décade                    −20 dB/décade
  └─────────────┬───────┬───────────────┬────────→ log ω
               ω₀₁     ω₀₂             ωₕ
```

Sur le palier, $H_v\simeq-\omega_{01}^2/\omega_{02}^3$ est une constante en secondes. Le déplacement $z$ est donc proportionnel à $\dot x$. On obtient un **capteur de vitesse** dans la bande demandée $\omega_{01}<\omega<\omega_{02}$, à l'écart de la transition basse.

En toute rigueur, le palier exige aussi $\omega\gg\omega_{01}/Q'$ pour que le terme linéaire soit négligeable devant le terme quadratique. Le seul rapport $\omega_{02}/\omega_{01}$ ne garantit pas ce comportement pour tout réglage. Si le terme linéaire domine, la pente est alors de $+20$ dB/décade.

## Bilan

- **Partie I** : loi de Hooke ($[E] = \mathrm{Pa}$) ; onde de compression dans une barre, équation de d'Alembert, $c_p = \sqrt{E/\rho} \approx 5{,}3$ km/s dans le granite ; bilan d'énergie volumique $\frac{\rho}{2}\dot{u}^2 + \frac{E}{2}u_x^2$ et vecteur de Poynting $S_x = -E u_x u_t$ (propagation unidirectionnelle).
- **Partie II** : couche cisaillée, PFD avec termes de cisaillement ($A = 1/(Eh)$) ; modèle quasi-statique ($K = \tau_0\ell^2/(u_0Eh)$ = rapport force de cisaillement / force de rappel élastique) ; Coulomb ($\tau_f = \tau_r = f\sigma_N$ en glissement vers $+x$, $\tau_f = \tau_c$ dans la zone restée fixe) ;
  profil parabolique $u = \frac{(\tau_c-\tau_r)(\ell_g^2-x^2)}{2Eh}$ ; $E_e = \frac{H(\tau_c-\tau_r)^2\ell_g^3}{3Eh}$, $W_{cis} = 2E_e$ ; taux de restitution $G = \frac{(\tau_c-\tau_r)^2\ell_g^2}{2Eh}$, croissant avec la taille de la zone (instable au-delà de $G_c$) ;
  pour $\tau_c>\tau_r$, $L_c = \frac{2\sqrt{2EhG_c}}{\tau_c-\tau_r}$, $\tau_{c\,lim} = \tau_r + \frac{\sqrt{2EhG_c}}{\ell_g}$.
- **Partie III** : Snell-Descartes $\frac{\sin i_1}{c_{p1}} = \frac{\sin i_2}{c_{p2}}$, $k_x = \frac{\omega}{c_{p1}}\sin i_1$ ; angle limite $\sin i_\ell = c_{p1}/c_{p2}$, onde évanescente de profondeur $\delta = \frac{c_{p1}}{\omega\sqrt{\sin^2 i_1 - \sin^2 i_\ell}}$ et vitesse de phase $c_{p1}/\sin i_1$ ; cône de Mach $\sin\theta_c = c_{p1}/c_{p2}$ ;
  ondes D, R, H : $T_D = x/c_1$, $T_R = \sqrt{x^2+4h^2}/c_1$, $T_H = x/c_2 + \frac{2h\cos i_\ell}{c_1}$, crossover $x_d = 2h\sqrt{\frac{c_2+c_1}{c_2-c_1}}$ ; courbe des premières arrivées brisée (D puis H) ;
  multicouche : $\sin\theta_1 = c_1/c_3$, $T_{H,23} = x/c_3 + \frac{2h_1\cos\theta_1}{c_1} + \frac{2h_2\cos i_\ell(2/3)}{c_2}$ ; couche de basse vitesse = couche invisible sur les premières arrivées.
- **Partie IV** : sismomètre mécanique $m\ddot{z}+\alpha\dot{z}+kz = -m\ddot{x}$, $H_{dm} = \frac{(\omega/\omega_0)^2}{1-(\omega/\omega_0)^2+j(\omega/\omega_0)/Q}$ (accéléromètre à BF, capteur de déplacement à HF), seuil $\ddot{x}_{min} = \omega_0^2\Delta z$ ;
  géophone : amortissement électromagnétique $\alpha' = \alpha + \sigma^2/R$, $\widetilde Q = m\omega_0/\alpha'$, capteur de vitesse à HF ($e \simeq \sigma\dot{x}$) ;
  asservissement en force : $H_d = \frac{m\omega^2}{k-m\omega^2+j\alpha'\omega+\sigma^2j\omega H(j\omega)}$, gain pur = amortissement, intégrateur = raideur ($\omega_0'^2 = \omega_0^2+g_2\sigma^2/m$), PI = contrôle de $\omega_0'$ et de l'amortissement ;
  PID large bande : $\omega_{02}^3 = \sigma^2g_3/m$, $\frac{1}{\omega_{01}^2} = \frac{\omega_0}{\widetilde Q\,\omega_{02}^3}+\frac{g_1}{g_3}$, capteur de vitesse passe-bande pour $Q'$ de l'ordre de l'unité et $\omega_{01}<\omega<\omega_{02}$.
