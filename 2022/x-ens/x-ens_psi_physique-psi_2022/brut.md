# X-ENS PSI — Physique PSI 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Physique de la filière PSI du concours X-ENS, session 2022 (épreuve XSR, mercredi 27 avril 2022, 08 h–12 h, durée 4 h, **calculatrice non autorisée**). Le sujet, « Étude et mesure des séismes », comporte 16 pages et **49 questions** en quatre parties :

- **Partie I — Ondes mécaniques dans les solides** (Q1–Q8) : loi de Hooke et module de Young, équation de d'Alembert des ondes de compression-dilatation dans une barre, célérité des ondes P, bilan d'énergie volumique et vecteur de Poynting ;
- **Partie II — Mécanisme de génération d'un séisme** (Q9–Q23) : couche de solide en cisaillement sur un substrat rigide, modèle de frottement de Coulomb, limite quasi-statique, énergie élastique et travail des cisaillements, taux de restitution d'énergie surfacique $G$, tailles et seuils limites, stabilité de la fracture ;
- **Partie III — Propagation d'ondes sismiques** (Q24–Q34) : lois de Snell-Descartes à une interface solide-solide, angle d'incidence limite et onde évanescente, cône de Mach, principe de réfraction sismique (ondes D, R, H), distance de crossover, sismogramme de la vallée du Connecticut, configuration multicouche, couche de basse vitesse ;
- **Partie IV — Détection des ondes sismiques : principe du géophone** (Q35–Q49) : sismomètre mécanique (oscillateur amorti, fonction de transfert, régimes capteur de déplacement / vitesse / accélération), géophone à rail de Laplace (amortissement électromagnétique, facteur de qualité, capteur de vitesse), asservissement en force et correcteur PID (sismomètre large bande).

Les parties III et IV sont indépendantes des parties I et II. Données : granite, $E_{gr} \simeq 70$ GPa, $\rho_{gr} \simeq 2500$ kg·m⁻³.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les figures (notamment le sismogramme de la figure 11 et le schéma-bloc de la figure 17) sont des images sans texte. Pour les questions qui s'y appuient (Q32, Q44), la méthode est donnée et les réponses déductibles du texte sont indiquées ; la limite est signalée dans la revue et aucune valeur de figure n'est inventée.

## Partie I — Ondes mécaniques dans les solides

### Q1
#### Solution
La loi de Hooke $\Delta L/L = \sigma/E$ relie deux grandeurs sans dimension à gauche ($\Delta L/L$) ; à droite $\sigma = F/S$ est une pression. On en déduit $[E] = [\sigma]$ :

$$[\sigma] = \frac{\mathrm{N}}{\mathrm{m}^2} = \mathrm{kg\cdot m^{-1}\cdot s^{-2}}$$

$$\boxed{[E] = \mathrm{Pa} = \mathrm{N\cdot m^{-2}} = \mathrm{kg\cdot m^{-1}\cdot s^{-2}}}$$

### Q2
#### Solution
Un matériau idéal parfaitement rigide ne se déforme pas ($\Delta L = 0$) quelle que soit la force finie appliquée : la loi de Hooke exige alors $E \to +\infty$.

$$\boxed{E \to +\infty \ \text{(rigidité parfaite)}}$$

### Q3
#### Solution
Au passage de l'onde, le plan initialement en $x$ est en $x + u(x,t)$ et celui en $x+dx$ en $x + dx + u(x+dx,t)$. La longueur de la tranche devient :

$$dx + u(x+dx,t) - u(x,t) = dx\left(1 + \frac{\partial u}{\partial x}\right)$$

soit, avec $\frac{\partial u}{\partial x} \ll 1$ :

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

$$\boxed{\frac{\partial^2 u}{\partial x^2} - \frac{1}{c_p^2}\frac{\partial^2 u}{\partial t^2} = 0 \quad \text{avec} \quad c_p = \sqrt{\frac{E}{\rho}}}$$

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

En multipliant par $E$ et en reconnaissant des dérivées totales :

$$\boxed{\frac{\partial}{\partial t}\left[\frac{\rho}{2}\left(\frac{\partial u}{\partial t}\right)^{2} + \frac{E}{2}\left(\frac{\partial u}{\partial x}\right)^{2}\right] = E\,\frac{\partial}{\partial x}\left(\frac{\partial u}{\partial x}\frac{\partial u}{\partial t}\right)}$$

Identification : $\frac{\rho}{2}(\partial u/\partial t)^2$ est l'**énergie volumique cinétique** ; $\frac{E}{2}(\partial u/\partial x)^2 = \frac{1}{2}\sigma\varepsilon$ (avec $\varepsilon = \partial u/\partial x$) est l'**énergie volumique potentielle élastique** ; le **vecteur de Poynting** est $\vec{S} = -E\,\frac{\partial u}{\partial x}\frac{\partial u}{\partial t}\,\vec{e_x}$. Pour une onde progressive $u = f(x - c_p t)$, $\partial u/\partial t = -c_p\,\partial u/\partial x$, donc $S_x = E c_p (\partial u/\partial x)^2 > 0$ : l'énergie se propage de manière **unidirectionnelle** selon $+\vec{e_x}$.

## Partie II — Mécanisme de génération d'un séisme

**II.A — Étude d'une couche de solide soumise à un cisaillement**

### Q9
#### Solution
Bilan des forces selon $\vec{e_x}$ sur la tranche $[x, x+dx]$ (volume $hH\,dx$) : traction longitudinale nette $hH\,\frac{\partial \sigma}{\partial x}dx$ (avec $\sigma = E\,\partial u/\partial x$), cisaillement au sommet $\tau_c H\,dx$ (selon $+\vec{e_x}$), frottement à l'interface $-\tau_f H\,dx$ ($\tau_f$ positif selon $-\vec{e_x}$). Les forces normales $\sigma_N$ et $\sigma_R$ se compensent selon $\vec{e_z}$. D'où :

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

Les nouveaux termes sont la **puissance volumique des cisaillements** : $\frac{\tau_c}{h}\frac{\partial u}{\partial t}$ (terme moteur, apporté par le cisaillement appliqué au sommet) et $-\frac{\tau_f}{h}\frac{\partial u}{\partial t}$ (terme résistant). C'est le terme $-\tau_f\,\frac{\partial u}{\partial t}$ par unité de surface d'interface qui traduit la puissance dissipée par frottement : il correspond à l'**échauffement de l'interface**.

**II.B — Premier modèle quasi-statique de fracture**

### Q12
#### Solution
Avec $x = \ell\tilde{x}$, $t = T\tilde{t}$, $u = u_0\tilde{u}$, $\tau = \tau_0\tilde{\tau}$, l'équation (4) devient :

$$\frac{\ell^2}{T^2 c_p^2}\frac{\partial^2 \tilde{u}}{\partial \tilde{t}^2} = \frac{\partial^2 \tilde{u}}{\partial \tilde{x}^2} + \frac{\tau_0\ell^2}{u_0 E h}(\tilde{\tau}_c - \tilde{\tau}_f)$$

En régime quasi-statique, $\ell/T \ll c_p$ donc $\frac{\ell^2}{T^2 c_p^2} \ll 1$ et le terme d'accélération est négligé :

$$\boxed{\frac{\partial^2 \tilde{u}}{\partial \tilde{x}^2} = -K\,(\tilde{\tau}_c - \tilde{\tau}_f) \quad \text{avec} \quad K = \frac{\tau_0\ell^2}{u_0 E h}}$$

### Q13
#### Solution
On réécrit $K = \dfrac{\tau_0 \ell}{Eh\,u_0/\ell}$ : au numérateur, la **force de cisaillement** appliquée (par unité de largeur, $\tau_0$ fois la longueur $\ell$ de la zone sollicitée) ; au dénominateur, la **force de rappel élastique** ($\sigma h = E\frac{u_0}{\ell}h$). Ainsi :

$$\boxed{K = \frac{F_{\text{cisaillement}}}{F_{\text{rappel élastique}}}}$$

### Q14
#### Solution
En glissement, le frottement de Coulomb à la limite donne, par unité de surface d'interface, $\|T\| = f\|N\|$ avec $N = \sigma_N$ ; la réaction tangentielle s'oppose au glissement. Avec $\tau_f$ positif selon $-\vec{e_x}$ (sens opposé au glissement) :

$$\boxed{\tau_f = \tau_r = f\,\sigma_N \quad \text{(zone en glissement)}}$$

### Q15
#### Solution
Dans une zone sans glissement, la couche reste collée au substrat :

$$\boxed{u(x,t) = 0 \quad \text{(condition de non-glissement)}}$$

L'équation (7) donne alors $\tau_f = Eh\frac{\partial^2 u}{\partial x^2} + \tau_c$ :

$$\boxed{\tau_f = \tau_c \quad \text{(frottement statique, avec } |\tau_f| \le \tau_r\text{)}}$$

### Q16
#### Solution
Régime quasi-statique, $\tau_c$ uniforme, zone déjà glissée $[ -\ell_g, \ell_g ]$ où $\tau_f = \tau_r$. L'équation (7) donne $\frac{\partial^2 u}{\partial x^2} = \frac{\tau_f - \tau_c}{Eh}$. Dans la zone glissée :

$$\frac{\partial^2 u}{\partial x^2} = -\frac{\tau_c - \tau_r}{Eh}$$

Par symétrie $\frac{\partial u}{\partial x}(0) = 0$, et $u$ est nul hors de la zone (Q15), d'où, par continuité en $x = \pm\ell_g$ :

$$\boxed{u(x) = \frac{(\tau_c - \tau_r)(\ell_g^2 - x^2)}{2Eh} \quad (|x| \le \ell_g)}$$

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
Par unité de surface de chaque face (supérieure et inférieure) de la couche, le travail des forces de cisaillement vaut $(\tau_c - \tau_f)u$. Intégré sur toute la couche (largeur $H$) :

$$W_{cis} = H\int_0^L (\tau_c - \tau_f)\,u\,dx$$

Comme $\tau_c - \tau_f = \tau_c - \tau_r$ sur $[ -\ell_g, \ell_g ]$ et 0 ailleurs :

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

$$\boxed{G(2\ell_g) = \frac{1}{H}\frac{d(W_{cis} - E_e)}{d(2\ell_g)} = \frac{(\tau_c-\tau_r)^2\ell_g^2}{2Eh} = \frac{(\tau_c-\tau_r)^2(2\ell_g)^2}{8Eh}}$$

Cette énergie accumulée est disponible au niveau de l'interface pour **rompre les micro-contacts** (énergie de fracture) et chauffer l'interface.

### Q21
#### Solution
La zone glissante progresse si l'énergie restituée couvre le coût de fracture des micro-contacts :

$$\boxed{G(2\ell_g) \ge G_c}$$

### Q22
#### Solution
$G(2\ell_g) = \frac{(\tau_c-\tau_r)^2(2\ell_g)^2}{8Eh}$ ; l'égalité $G = G_c$ donne, à $\tau_c$ fixée, la taille limite stable :

$$\boxed{L_c = \frac{2\sqrt{2EhG_c}}{\tau_c - \tau_r}}$$

et, à $2\ell_g$ fixée, le seuil de contrainte au-delà duquel l'interface est déstabilisée :

$$\boxed{\tau_{c\,lim} = \tau_r + \frac{\sqrt{2EhG_c}}{\ell_g}}$$

### Q23
#### Solution
$$\frac{dG}{d(2\ell_g)} = \frac{(\tau_c-\tau_r)^2\,(2\ell_g)}{4Eh} > 0$$

$G$ croît avec la taille de la zone : la croissance est **instable** (une fois $G > G_c$, l'écart se creuse tout seul). Si $G(2\ell_g) > G_c$, la zone glissante s'étend spontanément : c'est la fracture instable (séisme). Le surplus $G - G_c$, non stocké élastiquement, est converti en **énergie cinétique** de la couche (et en chaleur à l'interface) : oui, l'énergie cinétique volumique de la couche augmente — c'est ce qui alimente la rupture dynamique (négligée dans le modèle quasi-statique lui-même).

## Partie III — Propagation d'ondes sismiques

**III.A — Loi de Snell-Descartes pour des ondes sismiques à une interface**

### Q24
#### Solution
Le **plan d'incidence** est le plan contenant le vecteur d'onde incident et la normale à l'interface : ici le plan $(O, \vec{e_x}, \vec{e_z})$. **Première loi de Descartes** : les rayons incident, réfléchi et transmis appartiennent au plan d'incidence. L'égalité des composantes tangentielles (continuité de la phase à l'interface $z=0$, pour tout $x$ et tout $t$) s'écrit $k_{ix} = k_{rx} = k_{tx} = k_x$. Pour la réflexion, $k_r = k_i = \omega/c_{p1}$ et $k_{rx} = k_r\sin r = k_x$ donnent $r = i_1$. Pour la transmission, $k_t\sin i_2 = k_x$ avec $k_t = \omega/c_{p2}$ :

$$\frac{\sin i_1}{c_{p1}} = \frac{\sin i_2}{c_{p2}} \quad \text{(seconde loi de Snell-Descartes)}$$

$$\boxed{k_x = \frac{\omega}{c_{p1}}\sin i_1}$$

### Q25
#### Solution
Avec $c_{p1} < c_{p2}$, $\sin i_2 = \frac{c_{p2}}{c_{p1}}\sin i_1$ atteint 1 pour l'angle d'incidence limite :

$$\boxed{\sin i_\ell = \frac{c_{p1}}{c_{p2}}, \qquad i_\ell = \arcsin\frac{c_{p1}}{c_{p2}}}$$

### Q26
#### Solution
Onde réfléchie ($k_{rz} = -k_{iz} = -\frac{\omega}{c_{p1}}\cos i_1$) :

$$\boxed{\vec{k_r} = \frac{\omega}{c_{p1}}\left(\sin i_1\,\vec{e_x} - \cos i_1\,\vec{e_z}\right)}$$

Pour $i_1 > i_\ell$, $\sin i_2 > 1$ et $k_{tz} = \sqrt{k_t^2 - k_x^2}$ est imaginaire pur, $k_{tz} = j/\delta$ avec :

$$\boxed{\delta = \frac{c_{p1}}{\omega\sqrt{\sin^2 i_1 - \sin^2 i_\ell}} \quad (\text{longueur, en m})}$$

L'onde transmise s'écrit alors :

$$\vec{u_t}(M,t) = U_{t0}\,e^{-z/\delta}\,e^{j(\omega t - k_x x)}\,\vec{e_x}$$

C'est une **onde évanescente (inhomogène)** : polarisée selon $\vec{e_x}$, d'amplitude décroissant exponentiellement avec $z$ (profondeur de pénétration $\delta$), se propageant parallèlement à l'interface selon $+\vec{e_x}$ à la vitesse de phase :

$$\boxed{v_\varphi = \frac{\omega}{k_x} = \frac{c_{p1}}{\sin i_1} \ (\ge c_{p2})}$$

### Q27
#### Solution
À l'incidence limite, la perturbation de l'interface se déplace à $v = c_{p1}/\sin i_\ell = c_{p2} > c_{p1}$. En une durée $dt$, elle avance de $v\,dt$ et émet une ondelette circulaire de rayon $c_{p1}\,dt$ ; le front de Mach est la tangente à ces cercles (figure 9), donc :

$$\boxed{\sin\theta_c = \frac{c_{p1}\,dt}{v\,dt} = \frac{c_{p1}}{c_{p2}} = \sin i_\ell}$$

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

Asymptotes : $T_R(0) = \frac{2h}{c_1}$ ; quand $x \to \infty$, $T_R(x) \sim \frac{x}{c_1}$ (asymptote = droite de l'onde directe).

### Q30
#### Solution
À l'incidence limite $i_\ell$ (avec $\sin i_\ell = c_1/c_2$), le rayon transmis longe l'interface à la vitesse $c_2$ (onde de tête) : descente et remontée à l'angle $i_\ell$, segment horizontal le long de l'interface. Le rayon peut atteindre le récepteur s'il existe, c'est-à-dire si $x \ge 2h\tan i_\ell$. Durée :

$$T_H(x) = \frac{x - 2h\tan i_\ell}{c_2} + \frac{2h}{c_1\cos i_\ell}$$

$$\boxed{T_H(x) = \frac{x}{c_2} + \tau_1 \quad \text{avec} \quad \tau_1 = \frac{2h\cos i_\ell}{c_1} = \frac{2h}{c_1}\sqrt{1 - \frac{c_1^2}{c_2^2}}}$$

Condition d'existence :

$$\boxed{x \ge 2h\tan i_\ell = \frac{2hc_1}{\sqrt{c_2^2 - c_1^2}}}$$

### Q31
#### Solution
Allures : $T_D$ droite de pente $1/c_1$ passant par l'origine ; $T_R$ hyperbole, valeur $\frac{2h}{c_1}$ en $x=0$, asymptote $\frac{x}{c_1}$ ; $T_H$ droite de pente $1/c_2 < 1/c_1$, ordonnée à l'origine $\tau_1$. Distance de crossover $x_d$ où $T_H = T_D$ :

$$\boxed{x_d = \frac{\tau_1}{\frac{1}{c_1} - \frac{1}{c_2}} = 2h\sqrt{\frac{c_2 + c_1}{c_2 - c_1}}}$$

Au-delà de $x_d$, l'onde réfractée H est détectée la première. La courbe des premiers temps d'arrivée est une **courbe brisée** à deux segments de droite (D puis H) ; seules l'onde directe et l'onde réfractée (de tête) y participent — l'onde réfléchie arrive toujours après l'onde directe.

### Q32
#### Solution
**Méthode** (la figure 11 est une image non OCR-isée ; les valeurs numériques s'y lisent graphiquement et ne sont pas déductibles du texte seul — elles ne sont pas inventées ici). Sur le sismogramme, les premières arrivées forment deux segments de droite : pente $1/c_1$ (onde directe) puis pente $1/c_2$ (onde réfractée), avec ordonnée à l'origine $\tau_1$ et crossover $x_d$ ; les arrivées réfléchies forment des branches d'hyperbole au-dessus. On en déduit :

$$c_1 = \frac{1}{\text{pente}_1}, \qquad c_2 = \frac{1}{\text{pente}_2}$$

$$h = \frac{\tau_1 c_1}{2\cos i_\ell} = \frac{\tau_1 c_1}{2\sqrt{1 - (c_1/c_2)^2}}, \qquad x_d = 2h\sqrt{\frac{c_2+c_1}{c_2-c_1}}$$

résultats conformes aux prédictions de Q31 (deux couches sondées). Ce qui limite la portée en profondeur : l'**atténuation géométrique** (divergence, amplitude $\sim 1/r$), l'**absorption intrinsèque** du milieu, l'énergie finie de la source et le bruit ambiant — au-delà d'une certaine profondeur, les ondes réfractées arrivent trop faibles pour être les premières détectées.

### Q33
#### Solution
Trajets possibles : onde directe D (célérité $c_1$) ; ondes réfléchies sur les interfaces 1/2 et 2/3 ; ondes réfractées (de tête) longeant l'interface 1/2 (vitesse $c_2$) et l'interface 2/3 (vitesse $c_3$). Par Snell-Descartes appliqué aux deux interfaces, $\frac{\sin\theta_1}{c_1} = \frac{\sin i_\ell(2/3)}{c_3}$ avec $\sin i_\ell(2/3) = \frac{c_2}{c_3}$ :

$$\boxed{\sin\theta_1 = \frac{c_1}{c_3}, \qquad \theta_1 = \arcsin\frac{c_1}{c_3}}$$

Temps d'arrivée des ondes réfractées à l'interface 2/3 :

$$\boxed{T_{H,23}(x) = \frac{x}{c_3} + \frac{2h_1\cos\theta_1}{c_1} + \frac{2h_2\cos i_\ell(2/3)}{c_2}}$$

Sur le graphique des temps d'arrivée : trois droites (D, H12, H23) de pentes $1/c_1 > 1/c_2 > 1/c_3$ et les hyperboles de réflexion ; la courbe des premiers temps d'arrivée est la **ligne brisée enveloppe inférieure** (D, puis H12, puis H23). Elle donne les vitesses $c_1, c_2, c_3$ (inverses des pentes) et les épaisseurs $h_1, h_2$ (ordonnées à l'origine) : toute la **structure en couches** du sous-sol.

### Q34
#### Solution
Si $c_2 < c_1 < c_3$ (couche 2 de basse vitesse) : il n'existe pas d'incidence limite à l'interface 1/2 ($\sin i_\ell(1/2) = c_1/c_2 > 1$), donc **pas d'onde de tête le long de 1/2** ; les rayons transmis dans la couche 2 sont rabattus vers la normale et subissent une réflexion totale à l'interface 2/3, qui piège l'énergie (guide d'onde). Il reste l'onde directe, les ondes réfléchies, et éventuellement l'onde de tête sur 2/3 ($\sin\theta_1 = c_1/c_3 < 1$) mais affaiblie. **Limites principales de la méthode** : elle exige des vitesses croissantes avec la profondeur ; une couche de basse vitesse est « aveugle » (ni sa vitesse ni son épaisseur ne se lisent sur les premières arrivées) et elle crée des zones d'ombre dans le sismogramme.

## Partie IV — Détection des ondes sismiques : principe du géophone

**IV.A — Sismomètre mécanique** (mouvements unidirectionnels selon l'axe vertical $(Oz)$, $\vec{e_z}$ vertical descendant)

### Q35
#### Solution
Au repos sans secousse, la masse est soumise à son poids $mg\,\vec{e_z}$ et à la tension du ressort $-k(z - \ell_0)\vec{e_z}$ ($z$ = longueur du ressort) :

$$mg - k(z_{eq} - \ell_0) = 0$$

$$\boxed{z_{eq} = \ell_0 + \frac{mg}{k}}$$

### Q36
#### Solution
En séisme, le bâti se déplace de $x(t)$ dans le référentiel terrestre ; la position absolue de la masse est $z_m = x + z$. PFD dans le référentiel terrestre (galiléen), avec le frottement visqueux $-\alpha\dot z\,\vec{e_z}$ (vitesse relative dans le bâti) :

$$m\ddot{z}_m = mg - k(z_m - x - \ell_0) - \alpha\dot z$$

Avec $mg = k(z_{eq} - \ell_0)$ et $z_m = x + z$ :

$$\boxed{m\ddot{z} + \alpha\dot{z} + kz = -m\ddot{x}}$$

Le terme source $-m\ddot{x}$ est la **force d'inertie d'entraînement** $\vec{f}_{ie} = -m\ddot{x}\,\vec{e_z}$.

### Q37
#### Solution
En notation complexe ($x = \mathrm{Re}(Xe^{j\omega t})$, $z = \mathrm{Re}(Ze^{j\omega t})$) :

$$(-m\omega^2 + j\alpha\omega + k)Z = m\omega^2 X$$

$$\boxed{H_{dm} = \frac{Z}{X} = \frac{(\omega/\omega_0)^2}{1 - (\omega/\omega_0)^2 + j\,\dfrac{\omega/\omega_0}{Q}}}$$

Diagramme de Bode en amplitude pour $Q = 1/\sqrt{2}$ : à basse fréquence $|H_{dm}| \approx (\omega/\omega_0)^2$ (pente $+40$ dB/décade), maximum $\sqrt{2}$ ($+3$ dB) à $\omega = \omega_0$, puis $|H_{dm}| \to 1$ (0 dB) à haute fréquence. Interprétation : à basse fréquence $z \propto \ddot{x}$ (**accéléromètre**) ; autour de $\omega_0$, $z \propto \dot{x}$ (capteur de **vitesse**) ; à haute fréquence $z \propto x$ (capteur de **déplacement**).

### Q38
#### Solution
À très basse fréquence ($\omega \ll \omega_0$), l'équation du mouvement se réduit à $kz \approx -m\ddot{x}$ :

$$z \approx -\frac{\ddot{x}}{\omega_0^2}$$

Avec une résolution $\Delta z$ sur la mesure de $z$, l'accélération minimale résoluble est :

$$\boxed{|\ddot{x}|_{min} = \omega_0^2\,\Delta z = \frac{k}{m}\Delta z}$$

Pour optimiser (minimiser ce seuil) : diminuer la pulsation propre $\omega_0$, donc choisir une **raideur $k$ faible et une masse $m$ grande**.

**IV.B — Fonctionnement du géophone** (modèle du rail de Laplace, $\vec{B_0} = B_0\vec{e_x}$, $\sigma = \ell B_0$)

### Q39
#### Solution
Lorsque la barre (et son circuit) se déplace dans le champ $\vec{B_0}$, le flux magnétique à travers le circuit varie : d'après la **loi de Faraday**, il apparaît une f.e.m. d'induction $e = -\frac{d\Phi}{dt} = \ell B_0\dot z = \sigma\dot z$, donc un courant $i = e/R$ dans le circuit. Phénomène exploité : l'**induction électromagnétique** ; la force de Laplace résultante s'oppose au mouvement (loi de Lenz).

### Q40
#### Solution
Équation mécanique (la force de Laplace $-\sigma i\,\vec{e_z}$ s'oppose au mouvement) :

$$m\ddot{z} + \alpha\dot{z} + kz + \sigma i = -m\ddot{x}$$

Équation électrique (inductance propre négligée) :

$$e = \sigma\dot{z} = Ri$$

En reportant $i = \sigma\dot{z}/R$ dans l'équation mécanique :

$$\boxed{m\ddot{z} + \alpha'\dot{z} + kz = -m\ddot{x} \quad \text{avec} \quad \alpha' = \alpha + \frac{\sigma^2}{R}}$$

Le rail de Laplace ajoute un **amortissement visqueux électromagnétique** $\sigma^2/R$.

### Q41
#### Solution
$$\boxed{Q' = \frac{m\omega_0}{\alpha'} = \frac{m\omega_0}{\alpha + \sigma^2/R}}$$

**Protocole** : régler la résistance $R$ (résistance de shunt) pour que $\alpha' = m\omega_0$, soit $R = \frac{\sigma^2}{m\omega_0 - \alpha}$. Le régime critique ($Q' = 1$) est le retour le plus rapide à l'équilibre **sans dépassement ni oscillation** : la mesure des transitoires est alors fidèle.

### Q42
#### Solution
On mesure la tension aux bornes de $R$ : $U = Ri = e = \sigma\dot{z}$, soit $E = \sigma j\omega Z$. D'où :

$$\boxed{H_{de} = \frac{E}{X} = \sigma j\omega\,H_{dm} = \frac{\sigma\omega_0\,j(\omega/\omega_0)^3}{1 - (\omega/\omega_0)^2 + j(\omega/\omega_0)/Q'}}$$

À haute fréquence ($\omega \gg \omega_0$), $H_{dm} \to 1$, donc $E \approx \sigma j\omega X$ :

$$\boxed{U \approx \sigma\,\dot{x} \ \text{(en amplitude)}}$$

Dans la gamme haute fréquence, le géophone mesure la **vitesse** du bâti : c'est un **capteur de vitesse**. Limites d'utilisation : comportement **passe-haut** (à basse fréquence $|H_{de}| \propto \omega^3$, le signal tend vers 0) ; il n'est utilisable qu'au-dessus de $\omega_0$ environ.

**IV.C — Géophone asservi en force**

### Q43
#### Solution
La barre mobile est solidaire des deux rails ; le second rail, parcouru par le courant imposé $I$, exerce une force de Laplace supplémentaire $\sigma I\,\vec{e_z}$ :

$$\boxed{m\ddot{z} + \alpha'\dot{z} + kz = -m\ddot{x} + \sigma I}$$

### Q44
#### Solution
Le schéma-bloc (figure 17, image non OCR-isée) se complète à partir des équations $D(j\omega)Z = -m(j\omega)^2X + \sigma I$, avec $E = \sigma j\omega Z$ et $I = -H(j\omega)E$ :

```text
X --[ -m(jω)² ]--> ( + ) --[ 1/( m(jω)² + α' jω + k ) ]--> Z --[ σ jω ]--> E --[ -H(jω) ]--> I --[ σ ]--> (retour au +)
```

### Q45
#### Solution
En boucle fermée, avec $I = -H(j\omega)E = -H(j\omega)\sigma j\omega Z$ :

$$(k - m\omega^2 + j\alpha'\omega)Z = m\omega^2 X - \sigma^2 j\omega H(j\omega)Z$$

$$\boxed{H_d = \frac{Z}{X} = \frac{m\omega^2}{k - m\omega^2 + j\alpha'\omega + \sigma^2 j\omega H(j\omega)}}$$

### Q46
#### Solution
Si $H(j\omega) = g_1$ (gain pur positif), le terme $\sigma^2 j\omega g_1$ s'ajoute au frottement visqueux :

$$\alpha_{eff} = \alpha' + g_1\sigma^2$$

La pulsation propre $\omega_0$ est inchangée ; le **facteur de qualité diminue** (amortissement électromagnétique renforcé) : résonance plus basse, réponse plus amortie.

### Q47
#### Solution
Si $H(j\omega) = \frac{g_2}{j\omega}$, alors $\sigma^2 j\omega H = g_2\sigma^2$ : terme constant, équivalent à une raideur ajoutée. Nouvelle pulsation propre :

$$\boxed{\omega_0'^2 = \omega_0^2 + \frac{g_2\sigma^2}{m}}$$

Avantage : ce correcteur (intégrateur) **augmente la pulsation propre** — rétroaction en force de rappel qui contrôle la fréquence propre et maintient la barre quasi immobile sur une large plage. Nouvelle fonction de transfert :

$$H_d = \frac{m\omega^2}{k + g_2\sigma^2 - m\omega^2 + j\alpha'\omega}$$

Force appliquée par le second rail : $F = \sigma I = -\sigma H E = -g_2\sigma^2 Z = -g_2\sigma^2 H_d X$. En basse fréquence, $H_d \approx \frac{m\omega^2}{k+g_2\sigma^2}$, donc en temporel :

$$f \approx \frac{g_2\sigma^2}{k + g_2\sigma^2}\,m\ddot{x}$$

qui tend vers $m\ddot{x}$ quand $g_2\sigma^2 \gg k$ : en limite basse fréquence, la force de réaction **compense la force d'inertie d'entraînement** $(-m\ddot{x})$, la barre reste immobile — c'est l'utilité de la correction. Si l'on mesure la tension $u$ aux bornes d'une résistance $r$ en série avec le second rail ($u = rI$, $I = F/\sigma \propto \ddot{x}$), on obtient un **accéléromètre**.

### Q48
#### Solution
Pour contrôler à la fois la pulsation propre (terme en raideur) et le facteur de qualité (terme en amortissement), il faut un correcteur de la forme :

$$\boxed{H(j\omega) = g_1 + \frac{g_2}{j\omega}}$$

Réglage : $g_2 = \frac{m(\omega_0'^2 - \omega_0^2)}{\sigma^2}$ fixe la pulsation propre $\omega_0'$ ; $g_1 = \frac{m\omega_0' - \alpha'}{\sigma^2}$ amène le facteur de qualité à 1 (régime critique) tout en compensant la force d'inertie d'entraînement.

### Q49
#### Solution
Avec $H(j\omega) = g_1 + \frac{g_2}{j\omega} + \frac{g_3}{(j\omega)^2}$, le dénominateur de $H_v = \frac{Z}{j\omega X} = \frac{H_d}{j\omega}$ se développe et l'on obtient :

$$\boxed{\omega_{02}^2 = \frac{\sigma^2 g_3}{m}}$$

$$H_v = \frac{\omega^2/\omega_{02}^2}{1 - \dfrac{\omega^2}{\omega_{01}^2} + j\,\dfrac{\omega(\omega_0'^2 - \omega^2)}{\omega_{02}^2}} \quad \text{avec} \quad \omega_0'^2 = \omega_0^2 + \frac{\sigma^2 g_2}{m}$$

$$\boxed{\frac{1}{\omega_{01}^2} = \frac{\omega_0}{Q\,\omega_{02}^2} + \frac{g_1}{g_3}}$$

$$\boxed{\frac{1}{Q'} = \frac{\omega_0^2 + \dfrac{g_2}{g_3}\omega_{02}^2}{\omega_{01}\,\omega_{02}}}$$

(avec la convention usuelle $\omega_{01} = \omega_{02}$, $\frac{1}{Q'} = \frac{\omega_0^2 + (g_2/g_3)\omega_{02}^2}{\omega_{02}}$).

Diagramme de Bode asymptotique, pour $\omega_{02} \gg \omega_{01}$ : à basse fréquence $|H_v| \approx \omega^2/\omega_{02}^2$ (pente $+40$ dB/décade), **palier** $\approx \omega_{01}^2/\omega_{02}^2$ pour $\omega_{01} < \omega < \omega_{02}$, puis $|H_v| \approx 1/\omega$ (pente $-20$ dB/décade) au-delà de $\omega_{02}$ : comportement **passe-bande**. Pour $\omega_{01} < \omega < \omega_{02}$, $Z/(j\omega X) \approx$ constante, donc $z \propto \dot{x}$ : c'est un **capteur de vitesse large bande** (sismomètre large bande, type STS-1/STS-2 de GEOSCOPE).

## Bilan

- **Partie I** : loi de Hooke ($[E] = \mathrm{Pa}$) ; onde de compression dans une barre, équation de d'Alembert, $c_p = \sqrt{E/\rho} \approx 5{,}3$ km/s dans le granite ; bilan d'énergie volumique $\frac{\rho}{2}\dot{u}^2 + \frac{E}{2}u_x^2$ et vecteur de Poynting $S_x = -E u_x u_t$ (propagation unidirectionnelle).
- **Partie II** : couche cisaillée, PFD avec termes de cisaillement ($A = 1/(Eh)$) ; modèle quasi-statique ($K = \tau_0\ell^2/(u_0Eh)$ = rapport force de cisaillement / force de rappel élastique) ; Coulomb ($\tau_f = \tau_r = f\sigma_N$ en glissement, $\tau_f = \tau_c$ sinon) ; profil parabolique $u = \frac{(\tau_c-\tau_r)(\ell_g^2-x^2)}{2Eh}$ ; $E_e = \frac{H(\tau_c-\tau_r)^2\ell_g^3}{3Eh}$, $W_{cis} = 2E_e$ ; taux de restitution $G = \frac{(\tau_c-\tau_r)^2\ell_g^2}{2Eh}$, croissant avec la taille de la zone (instable au-delà de $G_c$) ; $L_c = \frac{2\sqrt{2EhG_c}}{\tau_c-\tau_r}$, $\tau_{c\,lim} = \tau_r + \frac{\sqrt{2EhG_c}}{\ell_g}$.
- **Partie III** : Snell-Descartes $\frac{\sin i_1}{c_{p1}} = \frac{\sin i_2}{c_{p2}}$, $k_x = \frac{\omega}{c_{p1}}\sin i_1$ ; angle limite $\sin i_\ell = c_{p1}/c_{p2}$, onde évanescente de profondeur $\delta = \frac{c_{p1}}{\omega\sqrt{\sin^2 i_1 - \sin^2 i_\ell}}$ et vitesse de phase $c_{p1}/\sin i_1$ ; cône de Mach $\sin\theta_c = c_{p1}/c_{p2}$ ; ondes D, R, H : $T_D = x/c_1$, $T_R = \sqrt{x^2+4h^2}/c_1$, $T_H = x/c_2 + \frac{2h\cos i_\ell}{c_1}$, crossover $x_d = 2h\sqrt{\frac{c_2+c_1}{c_2-c_1}}$ ; courbe des premières arrivées brisée (D puis H) ; multicouche : $\sin\theta_1 = c_1/c_3$, $T_{H,23} = x/c_3 + \frac{2h_1\cos\theta_1}{c_1} + \frac{2h_2\cos i_\ell(2/3)}{c_2}$ ; couche de basse vitesse = couche aveugle et zones d'ombre.
- **Partie IV** : sismomètre mécanique $m\ddot{z}+\alpha\dot{z}+kz = -m\ddot{x}$, $H_{dm} = \frac{(\omega/\omega_0)^2}{1-(\omega/\omega_0)^2+j(\omega/\omega_0)/Q}$ (accéléromètre à BF, capteur de déplacement à HF), seuil $\ddot{x}_{min} = \omega_0^2\Delta z$ ; géophone : amortissement électromagnétique $\alpha' = \alpha + \sigma^2/R$, $Q' = m\omega_0/\alpha'$, capteur de vitesse à HF ($U = \sigma\dot{x}$) ; asservissement en force : $H_d = \frac{m\omega^2}{k-m\omega^2+j\alpha'\omega+\sigma^2j\omega H(j\omega)}$, gain pur = amortissement, intégrateur = raideur ($\omega_0'^2 = \omega_0^2+g_2\sigma^2/m$), PI = contrôle de $\omega_0'$ et $Q'$ ; PID large bande : $\omega_{02}^2 = \sigma^2g_3/m$, $\frac{1}{\omega_{01}^2} = \frac{\omega_0}{Q\omega_{02}^2}+\frac{g_1}{g_3}$, capteur de vitesse passe-bande pour $\omega_{01}<\omega<\omega_{02}$.
- **Limites** : figures 11 (sismogramme) et 17 (schéma-bloc) non OCR-isées → méthode donnée pour Q32 et Q44, aucune valeur de figure inventée ; la limite est détaillée dans la revue.
