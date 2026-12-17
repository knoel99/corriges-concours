# Centrale-Supélec MP — Physique-chimie 2 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/7a5682c438f1c885fc1ef04d0366b75ef34b79cc#diff-d1fff42b127eda398a0591e51ed4798c0be4a390940570afad48fbc44ef53f9f) |

## Présentation du sujet

L’épreuve dure 4 heures, calculatrice autorisée. Ses deux parties sont indépendantes. Les Q1 à Q43 confrontent trois propriétés des ondes radio — réflexion, dispersion et amortissement — aux observations du radiotélescope de Parkes. Les Q44 à Q52 partent de l’identification de raies du potassium et portent sur l’oxydoréduction et les équilibres en solution. Les lectures graphiques sont données à la précision des figures.

## Partie I — La chasse au péritio

## I.A — Un miroir pour les ondes électromagnétiques

**I.A.1)**

### Q1
#### Solution

Avec $\rho$ la densité volumique de charge et $\vec j$ la densité de courant, les équations locales de Maxwell en unités SI sont
$$
\begin{aligned}
\nabla\cdot\vec E&=\rho/\varepsilon_0,\\
\nabla\cdot\vec B&=0,\\
\nabla\times\vec E&=-\partial_t\vec B,\\
\nabla\times\vec B&=\mu_0\vec j+\mu_0\varepsilon_0\partial_t\vec E.
\end{aligned}
$$
Dans la région considérée, **$\rho=0$ et $\vec j=\vec 0$** : la divergence de $\vec E$ est nulle et le rotationnel de $\vec B$ se réduit à $c^{-2}\partial_t\vec E$, avec $c^{-2}=\mu_0\varepsilon_0$. Les deux autres équations sont inchangées.

### Q2
#### Solution

Le rotationnel de Maxwell-Faraday vaut $-\partial_t(\nabla\times\vec B)=-c^{-2}\partial_t^2\vec E$. D’autre part, le double rotationnel de $\vec E$ vaut $\nabla(\nabla\cdot\vec E)-\Delta\vec E=-\Delta\vec E$. Ainsi,
$$\boxed{\Delta\vec E-\frac{1}{c^2}\partial_t^2\vec E=\vec 0.}$$

### Q3
#### Solution

À phase constante, $x=(\omega/k)t+\mathrm{constante}$. Pour $k,\omega>0$, l’onde plane progressive harmonique se propage **selon $Ox$, vers les $x$ croissants**. Son champ électrique garde la direction $\vec u_y$ : la polarisation est rectiligne. L’équation de propagation impose $-k^2+\omega^2/c^2=0$, soit
$$\boxed{k=\omega/c.}$$

### Q4
#### Solution

Un conducteur parfait est la limite d’un conducteur de résistivité nulle. La loi d’Ohm $\vec E=\vec j/\sigma_{\rm el}$, pour une densité de courant finie et une conductivité $\sigma_{\rm el}$ tendant vers l’infini, donne **$\vec E=\vec 0$ à l’intérieur**.

### Q5
#### Solution

La composante tangentielle de $\vec E$ est continue à l’interface, donc nulle en $x=0$ du côté du vide. L’onde incidente seule ne vérifie pas cette condition. L’onde réfléchie, transverse elle aussi, doit annuler en tout temps $E_0\cos(\omega t)\vec u_y$ à la surface. Il vient $\omega'=\omega$ et $\vec E_{0r}=-E_0\vec u_y$. La dispersion dans le vide impose $k'=k$. Ainsi,
$$\boxed{\vec E_r=-E_0\cos(\omega t+kx)\vec u_y.}$$
L’onde se propage **vers les $x$ décroissants**, avec une polarisation rectiligne selon $Oy$.

### Q6
#### Solution

Pour chaque onde progressive, $\vec B=(\vec u_{\rm prop}\times\vec E)/c$. Les deux champs magnétiques s’ajoutent en $x=0$, alors que les deux champs électriques s’y compensent. Les identités trigonométriques donnent, pour $x<0$,
$$\boxed{\vec E=2E_0\sin(kx)\sin(\omega t)\vec u_y,}$$
$$\boxed{\vec B=\frac{2E_0}{c}\cos(kx)\cos(\omega t)\vec u_z.}$$
Il s’agit d’une **onde stationnaire**, à nœuds fixes.

**I.A.2)**

### Q7
#### Solution

L’antenne est à l’abscisse $x=d-D$ par rapport à la plaque. Pour une constante de détection $\alpha>0$,
$$U(d)=2\alpha E_0^2\sin^2\!\big(k(d-D)\big).$$
Les minima successifs sont espacés de $\lambda/2$. Sur la figure 3, les minima extrêmes se situent vers $37{,}3\ \mathrm{cm}$ et $42{,}8\ \mathrm{cm}$. Ils délimitent quatre intervalles sur $\Delta d\simeq5{,}5\ \mathrm{cm}$. Avec $N=4$,
$$\boxed{f=\frac{Nc}{2\Delta d}\simeq 1{,}1\times10^{10}\ \mathrm{Hz}.}$$

### Q8
#### Solution

Exemple d’estimation de type B : compte tenu de la largeur des creux, on attribue à chaque position extrême une demi-largeur de lecture de $0{,}2\ \mathrm{cm}$, avec une loi uniforme. Pour deux lectures indépendantes, $u(\Delta d)=\sqrt{2}\,(0{,}2/\sqrt{3})\ \mathrm{cm}$. La propagation au premier ordre donne
$$u(f)=f\,\frac{u(\Delta d)}{\Delta d}\simeq 0{,}32\ \mathrm{GHz}.$$
Avec la valeur centrale $10{,}9\ \mathrm{GHz}$ de Q7 et l’incertitude-type constructeur fournie,
$$\boxed{E_N=\frac{|f-f_{\rm cons}|}{\sqrt{u(f)^2+u_{\rm cons}^2}}\simeq 0{,}1<2.}$$
**La mesure est compatible avec l’annonce du constructeur.** L’incertitude de lecture est ici une estimation, non une spécification de l’appareil.

**I.A.3)**

### Q9
#### Solution

$\mathrm{P}_1$ et $\mathrm{P}_2$ sont des miroirs. La plaque de bois S est partiellement transparente et partiellement réfléchissante : elle sépare l’onde incidente entre deux bras, puis recombine vers R une partie des ondes de retour. C’est l’analogue d’un **interféromètre de Michelson**.

### Q10
#### Solution

Notons $U_1,U_2$ les tensions que produirait chaque bras seul. Les champs reçus, cohérents et de même polarisation, s’ajoutent avant la détection quadratique. Un déplacement $x$ de $\mathrm{P}_2$ change le trajet aller-retour de $2x$. À une phase constante $\phi_0$ près,
$$\boxed{U(x)=U_1+U_2+2\sqrt{U_1U_2}\cos\!\left(\frac{4\pi x}{\lambda}+\phi_0\right).}$$
La période en déplacement est $i_x=\lambda/2$. Les oscillations de la figure 4 sont espacées d’environ $1{,}4\ \mathrm{cm}$, d’où **$f=c/(2i_x)\simeq 11\ \mathrm{GHz}$**.

### Q11
#### Solution

Les niveaux haut et bas sont de l’ordre de $6\ \mathrm V$ et $2\ \mathrm V$. Ainsi,
$$\boxed{\mathcal C=\frac{U_{\max}-U_{\min}}{U_{\max}+U_{\min}}\simeq 0{,}5.}$$
Les minima ne sont pas nuls. Des amplitudes différentes au récepteur, par exemple par divergence ou mauvais alignement dans l’un des bras, expliquent un contraste inférieur à un. Un fond détecté peut aussi le réduire.

**I.A.4)**

### Q12
#### Solution

Avec $\vec n_{\mathrm{vide}\to\text{métal}}=\vec u_x$, la relation de passage donne
$$-\frac{2E_0}{c}\cos(\omega t)\vec u_z=\mu_0\vec j_s\times\vec u_x.$$
Le courant étant tangent à la plaque,
$$\boxed{\vec j_s=\frac{2E_0}{\mu_0 c}\cos(\omega t)\vec u_y.}$$
**Les courants de surface oscillants** induits par l’onde incidente rayonnent le champ réfléchi.

### Q13
#### Solution

Soit $\vec s$ un vecteur unitaire porté par les barreaux. Dans le modèle idéal, la composante parallèle aux barreaux est réfléchie ; la composante perpendiculaire est transmise. Pour $x>0$,
$$\boxed{\vec E_t=E_0\cos(\omega t-kx)\big[\vec u_y-(\vec u_y\cdot\vec s)\vec s\big].}$$

- **Cas n°1, barreaux parallèles à $Oy$.** Le champ transmis est nul.
- **Cas n°2, barreaux parallèles à $Oz$.** Le champ transmis est identique au champ incident.
- **Cas n°3, barreaux selon $\vec s=(\vec u_y-\vec u_z)/\sqrt 2$.** Le champ transmis est
  $$\vec E_t=\frac{E_0}{2}\cos(\omega t-kx)(\vec u_y+\vec u_z).$$
  L’onde se propage vers $+x$. Elle est polarisée rectilignement perpendiculairement aux barreaux et son amplitude vaut $E_0/\sqrt 2$.

### Q14
#### Solution

La grille agit en transmission comme un **polariseur rectiligne**. Son axe passant est perpendiculaire aux barreaux.

**I.A.5)**

### Q15
#### Solution

On peut tendre un **treillis métallique à mailles croisées** sur une armature en paraboloïde. Le pas du maillage doit être très inférieur à la plus courte longueur d’onde utilisée, et les écarts de la surface au paraboloïde également petits devant cette longueur d’onde. Les deux directions de fils permettent la réflexion des deux polarisations. Le treillis est plus léger et offre moins de prise au vent qu’une tôle pleine.

## I.B — L’énigme des péritios

**I.B.1)**

### Q16
#### Solution

Pour l’onde transverse donnée, $\nabla\cdot\underline{\vec E}=-ik\underline E_x=0$. Maxwell-Gauss impose donc $\rho=e(n_c-n_e)=0$. Les ions étant immobiles, **$n_e=n_c=n$** : l’onde ne perturbe pas la densité électronique dans ce modèle.

### Q17
#### Solution

En régime harmonique de convention $\exp(i\omega t)$, $im\omega\underline{\vec v}=-e\underline{\vec E}$. Les ions ne contribuent pas au courant et $\underline{\vec j}=-ne\underline{\vec v}$. On obtient $\underline{\vec j}=\underline{\theta}_B\underline{\vec E}$ avec
$$\boxed{\underline{\theta}_B=\frac{ne^2}{im\omega}=-i\frac{ne^2}{m\omega}.}$$

### Q18
#### Solution

En prenant le rotationnel de Maxwell-Faraday et en utilisant Q16, on obtient
$$\Delta\vec E=\mu_0\partial_t\vec j+c^{-2}\partial_t^2\vec E.$$
Pour l’onde plane, $-k^2=i\mu_0\omega\underline{\theta}_B-\omega^2/c^2$. La substitution de Q17 donne
$$\boxed{k^2=\frac{\omega^2-\omega_p^2}{c^2},}$$
$$\boxed{\omega_p=\sqrt{\frac{ne^2}{m\varepsilon_0}}.}$$

### Q19
#### Solution

Un nombre d’onde réel non nul nécessite **$\omega>\omega_p$**. À la coupure $k=0$ ; en dessous, $k$ est imaginaire pur et le champ est évanescent.

### Q20
#### Solution

La dérivation de $\omega^2=\omega_p^2+c^2 k^2$ à densité fixée donne $v_g=c^2k/\omega$. Pour la propagation vers $+x$,
$$\boxed{v_g=c\sqrt{1-\frac{\omega_p^2}{\omega^2}}.}$$

**I.B.2)**

### Q21
#### Solution

La densité électronique peut varier le long du trajet. Il en va de même de $\omega_p$ et donc de $v_g$, même pour une pulsation donnée. **Il faut intégrer les temps élémentaires** $\mathrm d\ell/v_g(\ell,\omega)$.

### Q22
#### Solution

À très haute fréquence, $v_g$ tend vers $c$ tout au long du trajet. Ainsi **$t(\infty)=L/c$**, durée de propagation sur la même distance dans le vide.

### Q23
#### Solution

Puisque $v_g\le c$, **$\tau(\omega)\ge 0$**, avec inégalité stricte si un plasma de densité non nulle est traversé sur une longueur non nulle à fréquence finie. C’est le retard du paquet à cette fréquence par rapport à un signal de très haute fréquence émis au même instant.

### Q24
#### Solution

La densité indiquée vaut $10^2\ \mathrm{m^{-3}}$, soit $f_p=\omega_p/(2\pi)\simeq90\ \mathrm{Hz}$. Au gigahertz, $\omega_p^2/\omega^2\ll1$. Le développement de $(1-\omega_p^2/\omega^2)^{-1/2}$ au premier ordre donne
$$\tau(\omega)\simeq\frac{1}{2c\omega^2}\int_0^L\omega_p^2(\ell)\,\mathrm d\ell.$$
Avec $\omega=2\pi f$ et $n=n_e$,
$$\boxed{\tau(f)\simeq A\frac{\mathrm{DM}}{f^2},\qquad A=\frac{e^2}{8\pi^2\varepsilon_0mc}.}$$

### Q25
#### Solution

Avec les constantes de l’énoncé,
$$\boxed{A\simeq1{,}34\times10^{-7}\ \mathrm{m^2\,s^{-1}}.}$$
Cette unité correspond à $\mathrm{DM}$ en $\mathrm{m^{-2}}$, $f$ en hertz et $\tau$ en secondes.

### Q26
#### Solution

**Oui, qualitativement.** Le retard décroît avec la fréquence. Pour des composantes émises simultanément, les fréquences élevées sont donc reçues en premier, comme sur la crête descendante de la figure 6. Le seul sens de variation ne vérifie pas l’exposant $-2$.

### Q27
#### Solution

Prenons deux points de la crête du signal, aux fréquences $f_b<f_h$ et aux temps de réception $t_b>t_h$. La soustraction élimine le temps d’origine :
$$\boxed{\mathrm{DM}_{\rm SI}=\frac{t_b-t_h}{A(f_b^{-2}-f_h^{-2})}.}$$
Avec les temps en secondes et les fréquences en hertz, le résultat est en $\mathrm{m^{-2}}$. Comme $1\ \mathrm{pc\,cm^{-3}}=3{,}086\times10^{22}\ \mathrm{m^{-2}}$, il faut **diviser la valeur SI par $3{,}086\times10^{22}$** pour la conversion.

Sur la figure 6, on lit sur la crête environ $1480\ \mathrm{MHz}$ à $200\ \mathrm{ms}$ et $1320\ \mathrm{MHz}$ à $400\ \mathrm{ms}$. La différence des dates vaut environ $0{,}20\ \mathrm s$. L’application numérique donne
$$
\begin{aligned}
\mathrm{DM}_{\rm SI}&\simeq1{,}3\times10^{25}\ \mathrm{m^{-2}},\\
\mathrm{DM}&\simeq4{,}1\times10^2\ \mathrm{pc\,cm^{-3}}.
\end{aligned}
$$

### Q28
#### Solution

**Non, la dispersion seule ne permet pas d’exclure une origine extragalactique.** La valeur estimée en Q27 est bien de quelques centaines de $\mathrm{pc\,cm^{-3}}$. Une source locale peut également émettre des fréquences successives. Les directions de détection et les horaires constituent ici des indices indépendants en faveur d’une origine terrestre.

## I.C — Le four à micro-ondes

**I.C.1)**

### Q29
#### Solution

Le champ électrique tangentiel est nul sur chaque paroi. Sur $x=a$, les composantes $E_y,E_z$ contiennent $\sin(k_xa)$. Si l’une de ces composantes est non identiquement nulle, cette condition impose $\sin(k_xa)=0$.

Si seule $E_x$ subsiste, la divergence nulle impose l’indépendance de cette composante en $x$, donc $k_x=0$. On raisonne de même pour les autres faces :
$$
\begin{aligned}
k_x&=\frac{m\pi}{a},\\
k_y&=\frac{n\pi}{b},\\
k_z&=\frac{\ell\pi}{d}.
\end{aligned}
$$
Les indices peuvent être pris entiers non négatifs. Deux indices nuls annuleraient toutes les composantes. Si les trois sont non nuls, $\nabla\cdot\vec E=0$ impose $k_xE_1+k_yE_2+k_zE_3=0$.

### Q30
#### Solution

L’équation de d’Alembert appliquée à toute composante non nulle donne $\omega^2/c^2=k_x^2+k_y^2+k_z^2$. Ainsi,
$$\boxed{f_{mn\ell}=\frac c2\sqrt{\left(\frac m a\right)^2+\left(\frac n b\right)^2+\left(\frac{\ell}{d}\right)^2}.}$$

### Q31
#### Solution

Les taches sombres repèrent les zones de fort échauffement. Au bord $y=0$, seul le champ normal $E_y$ peut subsister. Il porte les facteurs $\sin(k_x x)$ et $\sin(k_z z)$. La figure 8b y montre trois ventres suivant $Oz$ et la figure 8c trois ventres suivant $Ox$.

On lit ainsi $\ell=3$ et $m=3$. En 8b, les rangées à $y=0$, $b/2$ et $b$ sont espacées d’une période du facteur $\cos^2(k_y y)$.

On en déduit $n=2$. Pour **$(m,n,\ell)=(3,2,3)$**, Q30 donne $f_{323}\simeq2{,}451\ \mathrm{GHz}$, en accord avec $2{,}45\ \mathrm{GHz}$.

Comme $m=3$ est impair, $E_x$ s’annule sur la coupe 8b en $x=a/2$. Il reste
$$2\langle E^2\rangle=E_2^2\cos^2(k_y y)\sin^2(k_z z)+E_3^2\sin^2(k_y y)\cos^2(k_z z).$$
Sur $y=0$, les trois taches correspondent aux ventres du champ normal $E_y$. Le facteur $\cos^2(2\pi y/b)$ explique les rangées à $y=b/2$ et $y=b$.

Sur $z=0$, seul $E_z$ peut subsister. Ses ventres éventuels se situent en $y=b/4$ et $y=3b/4$, où l’absence de taches nettes indique un échauffement trop faible pour marquer le papier. Au coin $y=z=0$, les deux composantes s’annulent.

**I.C.2)**

### Q32
#### Solution

Posons $k=n\pi/a$. Maxwell-Faraday donne $\partial_t B_z=-kE_0\cos(kx)\sin(\omega t)$. Sans champ statique superposé et avec $\omega=ck$,
$$
\begin{aligned}
\vec B&=B_0\cos(kx)\cos(\omega t)\vec u_z,\\
B_0&=\frac{E_0}{c}.
\end{aligned}
$$

### Q33
#### Solution

On intègre $\varepsilon_0 E^2/2+B^2/(2\mu_0)$ sur le volume. Les intégrales en $x$ de $\sin^2(kx)$ et de $\cos^2(kx)$ valent chacune $a/2$. Comme $\varepsilon_0E_0^2=B_0^2/\mu_0$, il reste
$$\boxed{W=\frac{SaB_0^2}{4\mu_0}.}$$
**L’énergie totale est constante** ; les parts électrique et magnétique varient de façon complémentaire.

**I.C.3)**

### Q34
#### Solution

Le rapport des amplitudes des courants de déplacement et de conduction est $\varepsilon_0\omega/\sigma$. À $2{,}45\ \mathrm{GHz}$, il vaut environ $9{,}1\times10^{-8}$. Dans l’acier considéré, Maxwell-Ampère se réduit donc à
$$\boxed{\nabla\times\vec B\simeq\mu_0\sigma\vec E.}$$

### Q35
#### Solution

Le rotationnel de Q34, avec $\nabla\cdot\vec B=0$ et Maxwell-Faraday, donne
$$\boxed{\partial_t\vec B=\frac{1}{\mu_0\sigma}\Delta\vec B.}$$
C’est une **équation de diffusion**, non invariante par renversement du temps : les variations spatiales s’atténuent. La diffusion de la température obéit à une équation analogue.

### Q36
#### Solution

L’énoncé donne deux directions incompatibles pour $\vec B$ : $\vec u_z$ dans la forme cherchée, $\vec u_y$ dans la condition en surface. On note $\vec u_t$ la même direction tangentielle dans les deux expressions. L’équation scalaire est $f''=i\mu_0\sigma\omega f$. En posant
$$\boxed{\delta=\sqrt{\frac{2}{\mu_0\sigma\omega}},}$$
les racines caractéristiques sont $\pm(1+i)/\delta$. La solution bornée à l’infini telle que $f(0)=B_0$ est $f(x)=B_0\exp[-(1+i)x/\delta]$. Le champ réel vaut
$$\boxed{\vec B(x,t)=B_0e^{-x/\delta}\cos(\omega t-x/\delta)\vec u_t.}$$

### Q37
#### Solution

Le champ pénètre dans le métal avec un retard de phase $x/\delta$ et une amplitude réduite d’un facteur $e^{-x/\delta}$. **$\delta$ est l’épaisseur de peau**, profondeur à laquelle l’amplitude vaut $1/e$ de sa valeur de surface.

### Q38
#### Solution

Pour les champs réels, la puissance volumique reçue du champ est
$$
\begin{aligned}
p_v&=\vec j\cdot\vec E\\
   &=\sigma E^2\\
   &=\frac{j^2}{\sigma}.
\end{aligned}
$$
Elle est dissipée par effet Joule.

### Q39
#### Solution

Pour $\vec u_t=\vec u_z$, l’amplitude complexe du courant vaut $-\partial_x\underline B_z/\mu_0$ selon $Oy$. On en déduit
$$\langle p_v(x)\rangle=\frac{|\underline j|^2}{2\sigma}=\frac{B_0^2}{\sigma\mu_0^2\delta^2}e^{-2x/\delta}.$$
Les champs de surface ont même amplitude sur les deux parois. Leur épaisseur est supposée grande devant $\delta$, ce qui permet d’intégrer jusqu’à l’infini dans chacune :
$$\boxed{\langle P\rangle=2S\int_0^\infty\langle p_v\rangle\,\mathrm dx=\frac{SB_0^2\omega\delta}{2\mu_0}.}$$

### Q40
#### Solution

L’énergie dissipée par période vaut $(2\pi/\omega)\langle P\rangle$. Avec l’énergie de Q33 et les pertes de Q39,
$$\boxed{Q=\frac{\omega W}{\langle P\rangle}=\frac{a}{2\delta}.}$$

### Q41
#### Solution

À la fréquence du four, $\delta=(\pi\mu_0\sigma f)^{-1/2}\simeq8{,}3\ \mathrm{\mu m}$. Pour $a=0{,}36\ \mathrm m$,
$$\boxed{Q\simeq2{,}2\times10^4.}$$

### Q42
#### Solution

Après extinction de la source, le bilan énergétique sur des durées grandes devant une période donne $\mathrm dW/\mathrm dt=-\langle P\rangle=-(\omega/Q)W$. Ainsi,
$$
\begin{aligned}
W(t)&=W(0)e^{-t/\tau},\\
\tau&=\frac{Q}{\omega}.
\end{aligned}
$$

### Q43
#### Solution

$$\boxed{\tau=\frac{Q}{2\pi f}\simeq1{,}4\ \mathrm{\mu s}.}$$
Cette durée est environ cent mille fois plus courte que quelques centaines de millisecondes. Ouvrir la cavité ajoute une voie de perte. **La simple libération du champ stocké dans le four ne rend pas compte d’un péritio** ; ce résultat n’exclut pas une émission transitoire de la source du four elle-même.

## Partie II — Le mystère des étoiles à éruptions de potassium

### Q44
#### Solution

À l’état fondamental, le potassium a pour configuration $1s^2\,2s^2\,2p^6\,3s^2\,3p^6\,4s^1$. C’est un **métal alcalin**, de la première colonne. La perte de l’électron $4s$ conduit à $\mathrm K^+$, de configuration $[\mathrm{Ar}]$ : nombre d’oxydation usuel **$+\mathrm I$**.

### Q45
#### Solution

Thermodynamiquement, l’eau est plus facile à oxyder que le chlorure d’après les potentiels standard $1{,}23$ et $1{,}36\ \mathrm V$. À la cathode, la formation de dihydrogène est favorisée par rapport au dépôt de sodium, le potentiel standard de $\mathrm{Na^+/Na}$ étant $-2{,}71\ \mathrm V$. Les demi-équations prévues, écrites avec l’eau, sont :

- **Anode :** $2\mathrm H_2\mathrm O\longrightarrow\mathrm O_2+4\mathrm H^++4e^-$.
- **Cathode :** $2\mathrm H_2\mathrm O+2e^-\longrightarrow\mathrm H_2+2\mathrm{OH^-}$.

### Q46
#### Solution

Les potentiels d’équilibre n’indiquent pas le courant réellement obtenu. La **surtension anodique de dégagement du dioxygène** peut être suffisamment grande pour que, à courant appréciable, l’oxydation $2\mathrm{Cl^-}\longrightarrow\mathrm{Cl_2}+2e^-$ soit observée avant celle de l’eau. Schéma des branches anodiques, à une même intensité positive $i_*$ :

```text
i
^                 / Cl₂         / O₂
|                /             /
| i* -----------•-------------•
|              /             /
+----------------------------------> E
```

Le classement des abscisses à $i_*$ est alors inverse du classement des potentiels d’équilibre.

### Q47
#### Solution

**A : $\mathrm{Cl^-}$** est la forme la plus réduite (chlore à $-\mathrm I$), aux bas potentiels. **B : $\mathrm{Cl_2}$** contient le chlore au degré zéro. Les deux formes à $+\mathrm I$ sont distinguées par leur acidité : **C : $\mathrm{HClO}$**, côté acide, et **D : $\mathrm{ClO^-}$**, côté basique.

### Q48
#### Solution

Sur la frontière A/B, $p_{\mathrm{Cl_2}}=p^\circ$ et $[\mathrm{Cl^-}]=c_0$. À $25\,^\circ\mathrm C$, Nernst donne, en volts,
$$E_{AB}=1{,}36-0{,}06\log_{10}(c_0/c^\circ),$$
avec $c^\circ=1\ \mathrm{mol\,L^{-1}}$. La figure 10 donne $E_{AB}\simeq1{,}42\ \mathrm V$ sur le palier horizontal. On en déduit
$$\boxed{c_0=c^\circ\,10^{(1{,}36-1{,}42)/0{,}06}\simeq0{,}10\ \mathrm{mol\,L^{-1}}.}$$

### Q49
#### Solution

Au-delà du point triple, le dichlore n’a plus de domaine de stabilité. Il subit une **dismutation** : une partie du chlore est réduite à $-\mathrm I$, l’autre oxydée à $+\mathrm I$.

- Pour $2{,}5<\mathrm{pH}<7{,}5$ :
$$\mathrm{Cl_2}+\mathrm H_2\mathrm O\longrightarrow\mathrm{Cl^-}+\mathrm{HClO}+\mathrm H^+.$$
- Pour $\mathrm{pH}>7{,}5$ :
$$\mathrm{Cl_2}+2\mathrm{OH^-}\longrightarrow\mathrm{Cl^-}+\mathrm{ClO^-}+\mathrm H_2\mathrm O.$$

### Q50
#### Solution

Pour être stable vis-à-vis du chlorure, $\mathrm{ClO^-}$ doit être au-dessus de la frontière $\mathrm{ClO^-/Cl^-}$. Pour l’être vis-à-vis du chlorate, il doit être au-dessous de la frontière $\mathrm{ClO_3^-/ClO^-}$. Or, sur la figure 11, la première frontière (trait plein) est au-dessus de la seconde (pointillés) dans le domaine basique.

En combinant deux réductions de l’hypochlorite en chlorure avec une oxydation de l’hypochlorite en chlorate, on échange quatre électrons :
$$\boxed{3\mathrm{ClO^-}\longrightarrow 2\mathrm{Cl^-}+\mathrm{ClO_3^-}.}$$
Avec les potentiels standard fournis et $RT\ln(10)/\mathcal F=0{,}06\ \mathrm V$,
$$\log_{10}K=\frac{4(1{,}73-1{,}32)}{0{,}06}\simeq27{,}3.$$
Ainsi **$K\simeq2\times10^{27}$** : l’instabilité est thermodynamique.

### Q51
#### Solution

Pour la précipitation écrite dans l’énoncé,
$$\Delta_r H^\circ=-397{,}7-(-252{,}4-104{,}0)=-41{,}3\ \mathrm{kJ\,mol^{-1}}.$$
D’après la relation de van ’t Hoff, $\mathrm d\ln K_{\text{préc}}/\mathrm dT=\Delta_r H^\circ/(RT^2)<0$. **Le refroidissement favorise donc la précipitation**, réaction exothermique.

### Q52
#### Solution

Pour la dissolution, $\Delta_{\rm diss}H^\circ=41{,}3\ \mathrm{kJ\,mol^{-1}}$ et $\Delta_{\rm diss}S^\circ=102{,}5+162{,}3-143{,}1=121{,}7\ \mathrm{J\,K^{-1}\,mol^{-1}}$. En négligeant leur variation avec $T$,
$$K_s(T)=\exp\!\left(\frac{\Delta_{\rm diss}S^\circ}{R}-\frac{\Delta_{\rm diss}H^\circ}{RT}\right).$$
En eau pure et en assimilant les activités aux concentrations réduites, $K_s=(s/c^\circ)^2$, où $s$ est la solubilité molaire. La masse molaire vaut $122{,}6\ \mathrm{g\,mol^{-1}}$.

| Température | $s=c^\circ\sqrt{K_s}$ | Solubilité massique $Ms$ |
|---|---:|---:|
| $75\,^\circ\mathrm C$ | $1{,}20\ \mathrm{mol\,L^{-1}}$ | **$1{,}47\times10^2\ \mathrm{g\,L^{-1}}$** |
| $10\,^\circ\mathrm C$ | $0{,}234\ \mathrm{mol\,L^{-1}}$ | **$28{,}7\ \mathrm{g\,L^{-1}}$** |

## Bilan

Les mesures centimétriques exploitent toutes deux une période spatiale de $\lambda/2$, mais l’une sonde une onde stationnaire et l’autre un trajet aller-retour variable. Une dérive en fréquence compatible avec la dispersion d’un plasma ne suffit pas à identifier une source astronomique. En revanche, le temps de décroissance de la cavité permet d’écarter un mécanisme précis : la restitution de son énergie stockée. En chimie, les potentiels et constantes d’équilibre déterminent des stabilités ; ils ne déterminent pas les vitesses de réaction.
