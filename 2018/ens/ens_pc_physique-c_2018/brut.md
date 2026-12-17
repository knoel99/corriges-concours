# ENS PC — Physique C 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette composition de six heures, avec calculatrice autorisée, porte sur la détection interférométrique des ondes gravitationnelles. Ses 60 questions se répartissent en trois parties indépendantes. La première étudie les déformations de l’espace, le rayonnement d’un système binaire et le signal GW150914. La deuxième modélise la suspension des miroirs et les cavités optiques d’un interféromètre. La troisième évalue les fluctuations dues au comptage des photons et à la pression de radiation.

## Partie I — Quelques propriétés des ondes gravitationnelles

**1.1 — Déformations de l’espace-temps**

### Q1

#### Solution

Sur la Terre assimilée à une sphère, $10\,000\ \mathrm{km}$ est un quart du périmètre. Le marcheur part du pôle Nord $N$, descend le méridien jusqu’à l’équateur en $A$, puis tourne à gauche, donc vers l’est. Il suit l’équateur sur un quart de tour jusqu’à $B$. Le retour minimal suit le méridien de $B$ jusqu’à $N$.

```text
N  (pôle Nord)
↓  ↖
↓    ↖  (méridien de retour)
A ───→ B  (équateur, vers l’est)
```

Tout trajet de l’équateur au pôle doit couvrir au moins un quart de circonférence, car sa longueur est au moins celle due à sa variation de colatitude seule. Le méridien atteint cette borne. La distance du retour est **$10\,000\ \mathrm{km}$**. Dans le plan, les deux trajets de $10\,000\ \mathrm{km}$ sont perpendiculaires et le plus court retour est l’hypoténuse.

$$\boxed{d_{\mathrm{plan}}=\sqrt{2}\times 10\,000\ \mathrm{km}}$$

Dans le plan, cela représente environ **$1{,}41\times10^4\ \mathrm{km}$**.

### Q2

#### Solution

Sur la sphère unité, le déplacement élémentaire s’écrit dans la base orthonormée sphérique

$$\mathrm d\vec r=\vec e_\theta\,\mathrm d\theta+\sin\theta\,\vec e_\phi\,\mathrm d\phi.$$

La norme au carré est donc $\mathrm d\theta^2+\sin^2\theta\,\mathrm d\phi^2$. Avec les conventions du sujet,

$$g=\begin{pmatrix}1&0\\0&\sin^2\theta\end{pmatrix}.$$

$$\mathrm d\vec v=\begin{pmatrix}\mathrm d\theta\\\mathrm d\phi\end{pmatrix}.$$

L’intégration de la norme le long de la courbe donne

$$\boxed{L=\int_C\sqrt{(\mathrm d\vec v)^{\mathsf T}g\,\mathrm d\vec v}.}$$

### Q3

#### Solution

Une **onde électromagnétique plane dans le vide** est transverse. Ses champs électrique et magnétique sont perpendiculaires au vecteur d’onde.

### Q4

#### Solution

Pour un déplacement non nul, posons $s=\sqrt{\mathrm dx^2+\mathrm dy^2}$ et $\varepsilon=(\mathrm d\vec r)^{\mathsf T}h\,\mathrm d\vec r/s^2$. Comme $\varepsilon=O(\|h\|)$, on développe $\mathrm dl=s\sqrt{1+\varepsilon}$ au premier ordre.

$$\boxed{\mathrm dl=s+\frac{(\mathrm d\vec r)^{\mathsf T}h\,\mathrm d\vec r}{2s}+O(s\|h\|^2).}$$

### Q5

#### Solution

Pour $\mathrm dy=0$, la correction relative au premier ordre est $h_{xx}/2$. À $z$ et $t$ fixés, cette composante est uniforme sur le segment. L’intégration donne

$$\boxed{L=L_0\left(1+\frac{h_{xx}}{2}\right).}$$

### Q6

#### Solution

La substitution d’une dépendance plane de phase $\vec k\cdot\vec r-\Omega t$ dans l’équation d’onde donne, sur la branche de pulsation positive,

$$\Omega=c\|\vec k\|.$$

La **vitesse de phase et la célérité de groupe valent toutes deux $c$**. La vitesse de groupe vectorielle est $c\vec k/\|\vec k\|$. On a

$$\boxed{\lambda=\frac{2\pi c}{\Omega}.}$$

**1.2 — Sources d’ondes gravitationnelles**

### Q7

#### Solution

$M$ est la **masse totale** et $\vec D/M$ est **le vecteur position du centre de masse**. Les composantes de $Q$ sont homogènes à un moment d’inertie, en $\mathrm{kg\,m^2}$.

### Q8

#### Solution

Le champ exact en $\vec R=R\vec e_z$ est

$$\boxed{\vec g=-G\sum_n m_n\frac{\vec R-\vec r_n}{\|\vec R-\vec r_n\|^3}.}$$

Posons $u_n=z_n/R$ et $b_n=r_n^2/R^2$. Au deuxième ordre en $r_n/R$, le facteur dimensionnel du dénominateur est $R^{-3}$ et son facteur sans dimension se développe selon

$$(1-2u_n+b_n)^{-3/2}=1+3u_n+\frac{15}{2}u_n^2-\frac32 b_n+O((r_n/R)^3).$$

En notant $\vec g^{(j)}$ la contribution d’ordre $j$, le produit par $\vec R-\vec r_n$ donne

$$\vec g^{(0)}=-\frac{GM}{R^2}\vec e_z.$$

$$\vec g^{(1)}=\frac{G}{R^3}\sum_n m_n\bigl(\vec r_n-3z_n\vec e_z\bigr).$$

$$\vec g^{(2)}=\frac{G}{R^4}\sum_n m_n\left[3z_n\vec r_n+\left(\frac32r_n^2-\frac{15}{2}z_n^2\right)\vec e_z\right].$$

Le reste est d’ordre $GM r_*^3/R^5$, où $r_*=\max_n r_n$.

### Q9

#### Solution

Les projections transverses de l’ordre deux s’identifient à l’aide de $Q_{xz}=\sum_n m_n x_nz_n$ et $Q_{yz}=\sum_n m_n y_nz_n$. Selon $z$, le terme quadratique est proportionnel à $\sum_n m_n(r_n^2-3z_n^2)$, soit $-3Q_{zz}$. On obtient à l’ordre demandé

$$\boxed{g_x=\frac{GD_x}{R^3}+\frac{3GQ_{xz}}{R^4}.}$$

$$\boxed{g_y=\frac{GD_y}{R^3}+\frac{3GQ_{yz}}{R^4}.}$$

$$\boxed{g_z=-\frac{GM}{R^2}-\frac{2GD_z}{R^3}-\frac{9GQ_{zz}}{2R^4}.}$$

### Q10

#### Solution

Comme $\|\vec D\|$ est au plus de l’ordre de $Mr$ et que $Q$ est de l’ordre de $Mr^2$ au plus, les ordres dipolaire et quadrupolaire sont, par rapport au terme monopolaire, **en $r/R$ et $(r/R)^2$**. Au centre de masse, le dipôle est nul. Pour $R\gg r$, le champ dominant est celui de la masse totale concentrée à l’origine.

### Q11

#### Solution

Le rayonnement se propage dans le vide à la vitesse $c$. La permittivité $\varepsilon_0$ intervient dans le couplage entre les charges et les champs. Si $\mathsf Q$ désigne la dimension d’une charge électrique, la loi de Coulomb donne $[\varepsilon_0]=\mathsf Q^2\mathsf T^2/(\mathsf M\mathsf L^3)$ et $[\ddot D_q]=\mathsf Q\mathsf L\mathsf T^{-2}$. Il vient

$$\boxed{\left[\frac{\|\ddot{\vec D}_q\|^2}{\varepsilon_0c^3}\right]=\mathsf M\mathsf L^2\mathsf T^{-3}.}$$

C’est la dimension d’une puissance.

### Q12

#### Solution

À direction fixée, l’aire interceptée par un angle solide fixé croît en $R^2$, donc le flux énergétique surfacique décroît en $R^{-2}$. Pour une onde plane dans le vide, ce flux est de l’ordre de $\varepsilon_0 c E^2$. La loi de puissance de la Q11 conduit à

$$\varepsilon_0 c E^2\sim \frac{\|\ddot{\vec D}_q\|^2}{\varepsilon_0 c^3R^2}.$$

$$\boxed{E\sim\frac{\|\ddot{\vec D}_q\|}{\varepsilon_0 c^2R}.}$$

Ce comportement vaut à un facteur angulaire près. Le champ rayonné est transverse et dépend du dipôle au temps retardé.

### Q13

#### Solution

Les masses sont constantes, donc $\ddot M=0$. La dérivée de $\vec D$ est la quantité de mouvement totale du système. Celle-ci se conserve pour le système isolé, d’où **$\ddot{\vec D}=\vec 0$**.

### Q14

#### Solution

**$\ddot Q$** représente la première contribution variable retenue après l’annulation des dérivées secondes du monopôle et du dipôle. **$G$** fixe le couplage gravitationnel, **$c$** intervient dans la propagation relativiste et **$R$** fixe l’atténuation en zone de rayonnement. Une amplitude d’onde décroît en $1/R$ quand la puissance se répartit sur une aire proportionnelle à $R^2$.

### Q15

#### Solution

La perturbation $h$ est sans dimension. Le produit $G\ddot Q$ a pour dimension $\mathsf L^5\mathsf T^{-4}$, comme $Rc^4$. La combinaison cherchée est

$$\boxed{\frac{G}{Rc^4}\ddot Q.}$$

**1.3 — Rayonnement gravitationnel d’un système binaire**

### Q16

#### Solution

Les deux masses sont séparées de $2r$. Pour l’une d’elles, la force gravitationnelle fournit l’accélération centripète.

$$mr\Omega^2=\frac{Gm^2}{4r^2}.$$

$$\boxed{r=\left(\frac{Gm}{4\Omega^2}\right)^{1/3}.}$$

$$\boxed{v=\left(\frac{Gm|\Omega|}{4}\right)^{1/3}.}$$

Le régime non relativiste impose **$Gm|\Omega|/(4c^3)\ll1$**.

### Q17

#### Solution

La somme des deux énergies cinétiques vaut $mv^2$. L’énergie potentielle de la paire est comptée une seule fois, avec le zéro à séparation infinie.

$$\boxed{E_c=\frac{Gm^2}{4r}.}$$

$$\boxed{E_p=-\frac{Gm^2}{2r}.}$$

On a $E_c/E_m=v^2/(2c^2)$ et $|E_p|/E_m=v^2/c^2$. Les deux énergies sont **petites en valeur absolue devant $E_m$** dans le régime non relativiste.

### Q18

#### Solution

Les deux masses opposées donnent la même contribution à $Q$. On note $C=\cos(2\Omega t)$ et $S=\sin(2\Omega t)$. Les produits des coordonnées se ramènent aux fonctions d’angle double.

$$\boxed{Q=mr^2\begin{pmatrix}\tfrac13+C&S&0\\S&\tfrac13-C&0\\0&0&-\tfrac23\end{pmatrix}.}$$

$$\boxed{\ddot Q=-4mr^2\Omega^2\begin{pmatrix}C&S&0\\S&-C&0\\0&0&0\end{pmatrix}.}$$

### Q19

#### Solution

Le bloc transverse de $\ddot Q$ est symétrique et de trace nulle. Dans la base de l’équation (18), les coefficients sont $h_+=h_{xx}$ et $h_\times=h_{xy}$. Posons $t_R=t-R/c$ et $A=8Gmr^2\Omega^2/(Rc^4)$. L’équation (15) donne

$$\boxed{h_+(t)=-A\cos(2\Omega t_R).}$$

$$\boxed{h_\times(t)=-A\sin(2\Omega t_R).}$$

### Q20

#### Solution

La pulsation gravitationnelle vaut $2|\Omega|$. La source, formée de masses identiques, retrouve la même configuration après un demi-tour.

$$\boxed{\nu=\frac{|\Omega|}{\pi}.}$$

### Q21

#### Solution

Les deux amplitudes sont **égales à $A$**, et les composantes sont en quadrature. C’était prévisible par symétrie. Une rotation de $45^\circ$ des axes transverses échange, au signe près, les deux composantes d’un tenseur symétrique de trace nulle. Pour une orbite circulaire observée suivant son axe, cette rotation équivaut à un changement de phase orbitale, qui laisse les amplitudes inchangées.

### Q22

#### Solution

La pulsation de l’onde étant double de celle de l’orbite,

$$\boxed{\frac{\lambda}{r}=\frac{\pi c}{v}.}$$

Le rapport est très grand devant $1$ puisque $v\ll c$. Le temps de traversée de la source, de l’ordre de $2r/c$, est négligeable devant le temps de variation du mouvement. On peut calculer les trajectoires avec l’interaction newtonienne instantanée. En électrocinétique, c’est l’analogue de **l’approximation des régimes quasi stationnaires (ARQS)**.

**1.4 — GW150914**

### Q23

#### Solution

À masses et distance fixées, la Q16 donne $r\propto|\Omega|^{-2/3}$. L’amplitude $A$, proportionnelle à $r^2\Omega^2$, croît donc en $\nu^{2/3}$. Une fréquence croissante s’accompagne d’une **rotation plus rapide et d’un rayon plus petit**. L’énergie mécanique

$$E_c+E_p=-\frac{Gm^2}{4r}$$

diminue, ce qui est cohérent avec l’énergie emportée par l’onde. La **fusion des deux trous noirs** met fin au mouvement binaire. Le trou noir résultant peut encore émettre un bref signal amorti pendant sa relaxation.

### Q24

#### Solution

Dans le modèle, le maximum est atteint à $\nu_{\max}$. En éliminant $r$ avec la Q16, on trouve pour chacune des deux polarisations

$$\bar h_{\max}=\frac{8Gm}{Rc^4}\left(\frac{Gm}{4}\right)^{2/3}(\pi\nu_{\max})^{2/3}.$$

Avec $m\simeq30\,M_\odot$, $R\simeq440\ \mathrm{Mpc}$ et $\nu_{\max}=150\ \mathrm{Hz}$, on obtient

$$\boxed{\bar h_{+,\max}\simeq 1{,}75\times10^{-21}.}$$

$$\boxed{\bar h_{\times,\max}\simeq 1{,}75\times10^{-21}.}$$

À cette fréquence, le modèle donne $r\simeq1{,}65\times10^5\ \mathrm m$ et $v/c\simeq0{,}259$. L’hypothèse non relativiste devient donc marginale à la fin du signal.

### Q25

#### Solution

Les bras sont alignés avec les axes. Les termes hors diagonale ne contribuent donc pas au premier ordre.

$$\boxed{\delta L_x(t)=\frac{L_0}{2}h_+(t).}$$

$$\boxed{\delta L_y(t)=-\frac{L_0}{2}h_+(t).}$$

Avec $L_0=4\,000\ \mathrm m$, la dilatation maximale vaut

$$\boxed{\delta L_{x,\max}\simeq3{,}49\times10^{-18}\ \mathrm m.}$$

C’est environ trois ordres de grandeur en dessous de la taille caractéristique d’un noyau atomique, qui est de l’ordre du femtomètre à quelques femtomètres.

## Partie II — Détection interférométrique d’ondes gravitationnelles

**2.1 — Miroirs suspendus**

### Q26

#### Solution

Pour un petit écart horizontal, la tension du fil a une composante horizontale $-Mgx/l$ au premier ordre. En notation complexe, l’équation et sa solution forcée hors résonance sont

$$M\ddot x+\frac{Mg}{l}x=Fe^{i\omega t}.$$

$$\omega_0=\sqrt{\frac{g}{l}}.$$

$$\boxed{x_0=\frac{F}{M(\omega_0^2-\omega^2)}.}$$

Pour $\omega\gg\omega_0$, $x_0\simeq-F/(M\omega^2)$. C’est la réponse harmonique d’une **masse libre**, obtenue avec $M\ddot x=Fe^{i\omega t}$.

### Q27

#### Solution

L’inclinaison du fil dépend de $x-x_f$. La force horizontale de rappel est donc $-M\omega_0^2(x-x_f)$.

$$\ddot x+\omega_0^2 x=\omega_0^2 x_f.$$

Avec $x_f=ae^{i\omega t}$, on retrouve l’équation de la Q26 avec une **amplitude de force équivalente $F_{\mathrm{eq}}=M\omega_0^2a$**.

### Q28

#### Solution

$$\boxed{H_1(\omega)=\frac{\omega_0^2}{\omega_0^2-\omega^2}.}$$

Le gain signé a deux branches de part et d’autre de l’asymptote verticale en $\omega_0$.

| Domaine | Allure de $H_1$ |
| --- | --- |
| $0\leq\omega<\omega_0$ | Croît de $1$ à $+\infty$. |
| $\omega_0<\omega$ | Croît de $-\infty$ à $0$ par valeurs négatives. |

```text
H₁             ╱  ⋮
↑             ╱   ⋮
│ 1 ────────╯     ⋮
├─────────────── ω₀ ─────────────────────→ ω
│                 ⋮              ╭───────
│                 ⋮         ╭────╯
│                 ⋮        ╱
│                 ⋮      ↓
```

C’est un **passe-bas du deuxième ordre**, avec une résonance idéale en $\omega_0$ dans ce modèle sans amortissement. On choisit $\omega_0$ très inférieure aux pulsations des vibrations à atténuer. Pour $N$ étages en cascade, les transferts se multiplient. Dans la limite $\omega\gg\omega_0$,

$$\boxed{H_N(\omega)\sim(-1)^N\left(\frac{\omega_0}{\omega}\right)^{2N}.}$$

**2.2 — Résonateurs optiques**

### Q29

#### Solution

L’enveloppe constante correspond à une **onde plane progressive monochromatique** se propageant selon $+\vec e_x$.

$$\boxed{\vec k=\frac{2\pi}{\lambda}\vec e_x.}$$

$$\boxed{\omega=\frac{2\pi c}{\lambda}.}$$

### Q30

#### Solution

Au miroir d’entrée, chaque onde sortante est la somme des contributions réfléchie et transmise qui se propagent dans son sens.

$$\boxed{E_o(t)=\rho E_i+\tau' E_b(t).}$$

$$\boxed{E_c(t)=\tau E_i+\rho' E_b(t).}$$

### Q31

#### Solution

L’absence de pertes impose $|E_i|^2+|E_b|^2=|E_o|^2+|E_c|^2$ quels que soient les champs incidents. En annulant chaque incident tour à tour, puis en identifiant le terme croisé pour des champs cohérents, on obtient

$$\rho^2+\tau^2=1.$$

$$\rho'^2+\tau'^2=1.$$

$$\rho\tau'+\tau\rho'=0.$$

La matrice réelle de diffusion a donc des colonnes orthonormées et, étant carrée, des lignes orthonormées aussi. Par exemple, $\rho^2+\tau'^2=1$. La positivité des coefficients de transmission impose **$\tau'=\tau$**, puis le terme croisé donne **$\rho'=-\rho$**.

### Q32

#### Solution

Le champ qui quitte ME vers MF à l’instant $t$ revient en $t+t_L$ après une réflexion d’amplitude $-1$. La longueur est prise constante pendant cet aller-retour.

$$\boxed{t_L=\frac{2L(t)}{c}.}$$

En comparant les champs complets en $x=0$ au départ et au retour, on trouve

$$E_b(t+t_L)e^{-i\omega(t+t_L)}=-E_c(t)e^{-i\omega t}.$$

$$\boxed{E_c(t)=-E_b(t+t_L)e^{-i\omega t_L}.}$$

### Q33

#### Solution

On pose $t_{L0}=2L_0/c$. Dans le terme de dérivée de l’enveloppe, on peut remplacer $t_L$ par $t_{L0}$.

$$-E_b(t+t_L)\simeq-E_b(t)-t_{L0}\dot E_b(t).$$

Comme $2kL_0=2\pi n$, le facteur de phase vérifie

$$e^{-i\omega t_L}=e^{-2ikx(t)}.$$

$$e^{-2ikx(t)}\simeq1-2ikx(t).$$

En écartant le produit de $kx$ et du terme de dérivée, on obtient

$$\boxed{E_c(t)\simeq-E_b(t)-t_{L0}\dot E_b(t)+2ikx(t)E_b(t).}$$

### Q34

#### Solution

On identifie cette expression à $E_c=\tau E_i-\rho E_b$. On obtient

$$t_{L0}\dot E_b=-\tau E_i-\bigl(1-\rho-2ikx(t)\bigr)E_b.$$

Sous la forme demandée,

$$\dot E_b=-\kappa\left[\frac{\tau}{1-\rho}E_i+\left(1-\frac{ix(t)}{\Lambda}\right)E_b\right].$$

$$\boxed{\kappa=\frac{c(1-\rho)}{2L_0}.}$$

$$\boxed{\Lambda=\frac{1-\rho}{2k}.}$$

Avec $1-\rho=1-\sqrt{1-T}\simeq T/2$,

$$\boxed{\kappa\simeq\frac{cT}{4L_0}.}$$

$$\boxed{\Lambda\simeq\frac{\lambda T}{8\pi}.}$$

### Q35

#### Solution

À résonance, on annule la dérivée dans l’équation de la Q34.

$$\boxed{E_{b,\mathrm{stat}}=-\frac{\tau}{1-\rho}E_i.}$$

La puissance du faisceau intracavité est proportionnelle à $|E_b|^2$.

$$P_{b,\max}=P_i\frac{T}{(1-\sqrt{1-T})^2}.$$

Pour $T=0{,}014$ et $P_i=100\ \mathrm W$,

$$\boxed{P_{b,\max}\simeq28{,}4\ \mathrm{kW}.}$$

### Q36

#### Solution

Après extinction, l’équation devient $\dot E_b=-\kappa E_b$ avec $E_b(0)=E_{b,\mathrm{stat}}$ dans le modèle d’enveloppe.

$$\boxed{E_b(t)=E_{b,\mathrm{stat}}\,e^{-\kappa t}.}$$

$$\boxed{P_b(t)=P_{b,\max}\,e^{-2\kappa t}.}$$

### Q37

#### Solution

Pour un écart constant $x_0$, on annule la dérivée dans la même équation.

$$\boxed{E_{b,\mathrm{stat}}(x_0)=-\frac{\tau E_i}{(1-\rho)(1-ix_0/\Lambda)}.}$$

$$\boxed{P_b(x_0)=\frac{P_iT}{(1-\rho)^2[1+(x_0/\Lambda)^2]}.}$$

La demi-puissance est obtenue en $|x_0|=\Lambda$. La précision typique autour de la résonance est donc

$$\Lambda=\frac{\lambda(1-\sqrt{1-T})}{4\pi}.$$

$$\boxed{\Lambda\simeq5{,}95\times10^{-10}\ \mathrm m.}$$

### Q38

#### Solution

Ici $x_0\simeq4{,}00\times10^{-18}\ \mathrm m$. Avec la valeur de la Q37,

$$\frac{x_0}{\Lambda}\simeq6{,}73\times10^{-9}.$$

Dans le produit $x(t)E_b(t)$, on garde donc uniquement $x(t)E_b^{(0)}$ au premier ordre. La composante constante de l’équation différentielle donne

$$\boxed{E_b^{(0)}=-\frac{\tau}{1-\rho}E_i.}$$

Le cosinus fournit une amplitude $x_0/2$ à chacune des fréquences latérales. En identifiant les termes en $e^{\mp i\Omega t}$, on obtient

$$(\kappa\mp i\Omega)E_b^{(\pm)}=\frac{i\kappa x_0}{2\Lambda}E_b^{(0)}.$$

$$\boxed{E_b^{(\pm)}=-i\,\frac{\tau x_0}{2(1-\rho)\Lambda}\,\frac{E_i}{1\mp i\Omega/\kappa}.}$$

### Q39

#### Solution

Notons $A=T[x_0/(2\Lambda)]^2/(1-\rho)^2$. Pour les deux bandes latérales,

$$\log_{10}\left|\frac{E_b^{(\pm)}}{E_i}\right|^2=\log_{10}A-\log_{10}\bigl[1+(\Omega/\kappa)^2\bigr].$$

Le tracé en fonction de $\log_{10}\Omega$ a un plateau à $\log_{10}A$, s’arrondit au voisinage de $\log_{10}\kappa$ et rejoint une droite de pente $-2$. Au point de coupure, l’ordonnée est $\log_{10}A-\log_{10}2$, soit une division par deux de la puissance et une baisse de $3\ \mathrm{dB}$.

```text
log₁₀(|Eb⁽±⁾/Ei|²)
```
              │─────────╮
              │         ╰╮
              │          ╰╲  pente −2
              │            ╲
              └─────────┬────────→ log₁₀ Ω
                      log₁₀ κ

La pulsation de coupure est $\Omega_c=\kappa$.

$$\boxed{\Omega_c\simeq2{,}63\times10^2\ \mathrm{rad\,s^{-1}}.}$$

La fréquence de coupure $\kappa/(2\pi)$ vaut **$41{,}9\ \mathrm{Hz}$**.

### Q40

#### Solution

On a $E_o=\rho E_i+\tau E_b$. La relation $\tau^2/(1-\rho)=1+\rho$ permet de simplifier le champ réfléchi, à l’ordre de la Q38.

$$\frac{E_o(t)}{E_i}=-1-\frac{i(1+\rho)x_0}{2\Lambda}\left(\frac{e^{-i\Omega t}}{1-i\Omega/\kappa}+\frac{e^{i\Omega t}}{1+i\Omega/\kappa}\right).$$

Pour $\Omega\ll\kappa$, on remplace les dénominateurs par $1$. À l’ordre dominant en $T$ dans le facteur $1+\rho$, on obtient

$$\boxed{E_o(t)\simeq-\left(1+\frac{2ix_0}{\Lambda}\cos(\Omega t)\right)E_i.}$$

**2.3 — Interféromètre de Michelson**

### Q41

#### Solution

Chaque champ part avec l’amplitude $E_0/\sqrt2$ et gagne la phase $kl_j$ au cours de l’aller. Par définition de $l_x$ et $l_y$, les facteurs de propagation sont $e^{i\theta/2}$ et $e^{-i\theta/2}$.

$$\boxed{E_{ix}(l_x\vec e_x,t)=\frac{E_0}{\sqrt2}e^{-i\omega t}e^{i\theta/2}.}$$

$$\boxed{E_{iy}(l_y\vec e_y,t)=\frac{E_0}{\sqrt2}e^{-i\omega t}e^{-i\theta/2}.}$$

### Q42

#### Solution

On note $x(t)=x_0\cos(\Omega t)$. Les écarts de longueur des deux cavités sont respectivement $x(t)$ et $-x(t)$. La Q40 donne, aux miroirs d’entrée,

$$\boxed{E_{ox}(l_x\vec e_x,t)\simeq-\frac{E_0}{\sqrt2}e^{-i\omega t}e^{i\theta/2}\left(1+\frac{2ix(t)}{\Lambda}\right).}$$

$$\boxed{E_{oy}(l_y\vec e_y,t)\simeq-\frac{E_0}{\sqrt2}e^{-i\omega t}e^{-i\theta/2}\left(1-\frac{2ix(t)}{\Lambda}\right).}$$

### Q43

#### Solution

Au retour, le retard de l’enveloppe est négligeable, mais la porteuse acquiert de nouveau le facteur $e^{ikl_j}$.

$$E_{ox}(\vec0,t)\simeq-\frac{E_0}{\sqrt2}e^{-i\omega t}e^{i\theta}\left(1+\frac{2ix(t)}{\Lambda}\right).$$

$$E_{oy}(\vec0,t)\simeq-\frac{E_0}{\sqrt2}e^{-i\omega t}e^{-i\theta}\left(1-\frac{2ix(t)}{\Lambda}\right).$$

La séparatrice combine ces champs selon l’équation (27).

$$\boxed{E_D(\vec0,t)\simeq i E_0e^{-i\omega t}\left(\sin\theta+\frac{2x(t)}{\Lambda}\cos\theta\right).}$$

### Q44

#### Solution

En régime quasi statique, la cavité réfléchit toute la puissance incidente. D’après la Q40, à l’ordre retenu dans le déphasage, les coefficients des deux cavités se mettent sous la forme $-e^{\pm 2ix(t)/\Lambda}$. On peut donc écrire

$$\boxed{P_D\simeq P_0\sin^2\left(\theta+\frac{2x(t)}{\Lambda}\right).}$$

Le carré du champ linéarisé de la Q43 redonne le développement au premier ordre pour $\theta$ quelconque et le premier terme quadratique à frange sombre. Pour une amplitude gravitationnelle $h_G$, le déphasage associé au signal a pour amplitude

$$\frac{2x_0}{\Lambda}=\frac{L_0h_G}{\Lambda}.$$

Comme $\Lambda\propto T$, multiplier $L_0$ par un facteur $a>1$ ou diviser $T$ par $a$ multiplie le gain de conversion de la déformation en phase par $a$. La pulsation de coupure $\kappa\simeq cT/(4L_0)$ **est divisée par $a$**.

### Q45

#### Solution

À frange sombre, le premier terme non nul est quadratique. Dans l’approximation quasi statique et à l’ordre dominant en $T$,

$$P_{\max}\simeq P_0\left(\frac{8\pi L_0h_G}{\lambda T}\right)^2.$$

Pour $x_0=2{,}00\times10^{-18}\ \mathrm m$ et les données indiquées,

$$\boxed{P_{\max}\simeq9{,}11\times10^{-15}\ \mathrm W.}$$

En notant $h_{\mathrm P}$ la constante de Planck, l’énergie d’un photon est $h_{\mathrm P}c/\lambda$. Le flux maximal vaut

$$\Phi_{\max}=\frac{\lambda P_{\max}}{h_{\mathrm P}c}.$$

$$\boxed{\Phi_{\max}\simeq4{,}87\times10^4\ \mathrm{s^{-1}}.}$$

## Partie III — Limites quantiques à la sensibilité des détecteurs

**3.1 — Bruit de grenaille**

### Q46

#### Solution

Chaque photon transporte l’énergie $h_{\mathrm P}c/\lambda$, où $h_{\mathrm P}=2\pi\hbar$.

$$\boxed{\Phi=\frac{P\lambda}{h_{\mathrm P}c}.}$$

Posons $\mu=\Phi t$. Dans la somme de la moyenne, $m/m!=1/(m-1)!$ pour $m\geq1$. Dans le moment factoriel, $m(m-1)/m!=1/(m-2)!$ pour $m\geq2$. La somme exponentielle donne

$$\boxed{\langle m\rangle=\mu.}$$

$$\langle m(m-1)\rangle=\mu^2.$$

Ainsi $\langle m^2\rangle=\mu^2+\mu$ et

$$\boxed{\Delta m=\sqrt{\Phi t}.}$$

### Q47

#### Solution

Les flux moyens sont

$$\Phi_T=T\Phi.$$

$$\Phi_R=(1-T)\Phi.$$

Conditionnellement à $k+l$ incidents, le nombre transmis suit une loi binomiale. La probabilité demandée vaut

$$\mathbb P(k,l\mid k+l)=\binom{k+l}{k}T^k(1-T)^l.$$

En multipliant par la probabilité de $k+l$ incidents et en répartissant le facteur exponentiel, on trouve

$$\boxed{P(k,l,t)=\left[e^{-\Phi_Tt}\frac{(\Phi_Tt)^k}{k!}\right]\left[e^{-\Phi_Rt}\frac{(\Phi_Rt)^l}{l!}\right].}$$

C’est le produit de deux lois de Poisson. Les deux nombres sont donc **indépendants** lorsque le total incident fluctue selon la loi donnée.

### Q48

#### Solution

Pour $\mu=\langle m\rangle\gg1$, on a $\Delta m/\mu=1/\sqrt\mu\ll1$. Le développement au premier ordre autour de $\mu$ donne

$$\sqrt m\simeq\sqrt\mu+\frac{m-\mu}{2\sqrt\mu}.$$

Le terme linéaire a une moyenne nulle. Sa variance vaut $\operatorname{Var}(m)/(4\mu)=1/4$. À l’ordre de cette linéarisation,

$$\boxed{\langle\sqrt m\rangle\simeq\sqrt\mu.}$$

$$\boxed{\Delta\sqrt m\simeq\frac12.}$$

### Q49

#### Solution

La séparation du faisceau donne un facteur $1/\sqrt2$ à l’aller et à la recombinaison. Les miroirs parfaits introduisent un signe moins et les phases d’aller-retour valent $2kL_x$ et $2kL_y$. Ainsi

$$E_D(\vec0,t)=\frac{E_0(\vec0,t)}{2}\left(e^{2ikL_x}-e^{2ikL_y}\right).$$

Avec $k=2\pi/\lambda$ et $u=\theta+kL_0h_G$, les phases sont $2kL_0+u$ et $2kL_0-u$.

$$\boxed{E_D(\vec0,t)=i E_0(\vec0,t)e^{2ikL_0}\sin u.}$$

$$\boxed{P_D=P_0\sin^2u.}$$

### Q50

#### Solution

L’énergie par photon est la même pour le faisceau incident et le faisceau détecté. La loi de Poisson au détecteur donne

$$\boxed{\Phi_D=\Phi_0\sin^2u.}$$

$$\boxed{\langle m_D\rangle=\Phi_0 t\sin^2u.}$$

$$\boxed{\Delta m_D=\sqrt{\Phi_0 t}\,|\sin u|.}$$

### Q51

#### Solution

En dérivant par rapport à $h_G$, on obtient

$$\boxed{\left|\frac{\partial\langle m_D\rangle}{\partial h_G}\right|=\Phi_0t\,kL_0|\sin(2u)|.}$$

Quand $h_G\to0$, le maximum $\Phi_0 t\,kL_0$ est atteint pour $\theta=\pi/4+j\pi/2$ dans l’intervalle prescrit. On peut retenir $\theta_1=\pi/4$. À chacun de ces réglages,

$$\boxed{\langle m_D\rangle\longrightarrow\frac{\Phi_0t}{2}.}$$

### Q52

#### Solution

Pour $\sin u\ne0$,

$$\boxed{\frac{1}{\Delta m_D}\frac{\partial\langle m_D\rangle}{\partial h_G}=2kL_0\sqrt{\Phi_0 t}\,\cos u\,\operatorname{sgn}(\sin u).}$$

En valeur absolue, le rapport est maximal à l’approche d’une frange sombre. Pour la branche $h_G\to0^+$ retenue ensuite, le maximum signé vaut $2kL_0\sqrt{\Phi_0t}$ pour **$\theta_2=0$ modulo $\pi$**. Au point sombre exact, le quotient est indéfini et le rapport signé change de signe en traversant la frange.

La précision locale est gouvernée par le bruit du comptage rapporté à la pente. À $\theta_1$, le module du rapport vaut seulement $1/\sqrt2$ de sa valeur limite à $\theta_2$.

### Q53

#### Solution

À $\theta=0$ et pour $0<h_GL_0/\lambda\ll1$, le terme d’ordre le plus bas est le terme quadratique. Pour estimer $h_G$, on inverse la loi en remplaçant la moyenne par le comptage observé et en choisissant la racine positive.

$$m_D\simeq \Phi_0 t(kL_0h_G)^2.$$

$$h_G\simeq\frac{\sqrt{m_D}}{kL_0\sqrt{\Phi_0t}}.$$

Pour un grand comptage moyen, la Q48 donne

$$\boxed{\Delta h_G^{(D)}=\frac{1}{2kL_0\sqrt{\Phi_0t}}.}$$

**3.2 — Fluctuations de la pression de radiation**

### Q54

#### Solution

Chaque bras reçoit la moitié du flux laser et son miroir réfléchit tous les photons qui l’atteignent. La Q47 implique que $m_x$ et $m_y$ sont **indépendants** dans ce modèle. Pour $j=x$ ou $j=y$,

$$\boxed{\langle m_j\rangle=\frac{\Phi_0t}{2}.}$$

$$\boxed{\Delta m_j=\sqrt{\frac{\Phi_0t}{2}}.}$$

### Q55

#### Solution

La quantité de mouvement du photon est $\hbar\vec k$. Après rétroréflexion elle vaut $-\hbar\vec k$. Le miroir reçoit donc **$2\hbar\vec k$** par photon, dans le sens incident. Le flux par bras étant $\Phi_0/2$, la norme de la force moyenne est

$$F=\hbar k\Phi_0.$$

$$\boxed{F=\frac{P_0}{c}.}$$

### Q56

#### Solution

La compensation de la pression moyenne laisse subsister l’impulsion fluctuante. Pour chaque bras $j$, l’écart-type de l’impulsion reçue pendant l’intervalle précédent vaut

$$\boxed{\Delta p_j=2\hbar k\sqrt{\frac{\Phi_0t}{2}}.}$$

L’écart-type de la vitesse acquise est alors

$$\boxed{\Delta v_j=\frac{2\hbar k}{M}\sqrt{\frac{\Phi_0t}{2}}.}$$

Dans le modèle proposé, on reporte cette vitesse sur le mouvement libre pendant l’intervalle suivant de durée $t$. Cela donne

$$\boxed{\Delta L_j=\frac{2\hbar k t}{M}\sqrt{\frac{\Phi_0t}{2}}.}$$

### Q57

#### Solution

Les fluctuations des deux miroirs étant indépendantes, les variances s’ajoutent pour la différence de longueurs.

$$\boxed{\Delta(L_y-L_x)=\frac{2\hbar k t}{M}\sqrt{\Phi_0t}.}$$

D’après les équations (31) et (32), $L_y-L_x$ varie de $-L_0$ fois la variation de $h_G$. On en déduit

$$\boxed{\Delta h_G^{(P)}=\frac{2\hbar k t}{ML_0}\sqrt{\Phi_0 t}.}$$

**3.3 — Limite quantique standard**

### Q58

#### Solution

On additionne les variances de la Q53 et de la Q57. En remplaçant $\Phi_0$ par $P_0/(\hbar c k)$ et $k$ par $2\pi/\lambda$, on obtient

$$\boxed{\Delta h_G=\frac1{L_0}\sqrt{\frac{\hbar c\lambda}{8\pi P_0 t}+\frac{8\pi\hbar P_0t^3}{\lambda cM^2}}.}$$

### Q59

#### Solution

La fréquence d’échantillonnage doit dépasser $2f_{\max}$. La valeur limite de la période d’échantillonnage est

$$t_{\max}=\frac{1}{2f_{\max}}.$$

$$\boxed{t_{\max}\simeq2{,}00\ \mathrm{ms}.}$$

À cette borne, avec $L_0=4\,000\ \mathrm m$ et $P_0=20\ \mathrm W$, la formule donne

$$\boxed{\Delta h_{G,\mathrm{réel}}\simeq4{,}58\times10^{-20}.}$$

Cette estimation est supérieure à $10^{-21}$. Pour ces paramètres, la Q50 donne seulement $\langle m_D\rangle\simeq1{,}19\times10^{-4}$ au niveau du signal considéré. Le calcul de l’écart-type extrapole donc la formule de grand comptage de la Q53. La probabilité de recevoir au moins un photon sur un échantillon, $1-e^{-\langle m_D\rangle}$, est elle-même d’environ $1{,}19\times10^{-4}$.

Avec $L'_0=1\,000\ \mathrm{km}$ et $P'_0=100\ \mathrm{kW}$, le comptage moyen est grand et on obtient

$$\boxed{\Delta h_{G,\mathrm{effectif}}\simeq2{,}59\times10^{-24}.}$$

Le bruit calculé avec les valeurs effectives est **inférieur au signal**.

### Q60

#### Solution

À paramètres fixés, $(\Delta h_G)^2$ est de la forme $A/P_0+BP_0$ avec $A,B>0$. Le minimum est unique et atteint à l’égalité des deux termes, par annulation de la dérivée.

$$\boxed{P_{\mathrm{opt}}=\frac{Mc\lambda}{8\pi t^2}.}$$

$$\boxed{\Delta h_{G,\min}=\frac1{L_0}\sqrt{\frac{2\hbar t}{M}}.}$$

La limite est indépendante de la puissance et de la longueur d’onde du laser. Avec $t=1{,}00\ \mathrm{ms}$ et $L'_0=10^6\ \mathrm m$,

$$\boxed{\Delta h_{G,\min}\simeq7{,}26\times10^{-26}.}$$

$$\boxed{P_{\mathrm{opt}}\simeq5{,}08\times10^8\ \mathrm W.}$$

**La puissance effective de $100\ \mathrm{kW}$ est insuffisante pour atteindre l’optimum.** Le bruit de grenaille domine encore à cette puissance.

## Bilan

Le système binaire émet à deux fois la fréquence orbitale. Pour GW150914, le modèle donne une déformation maximale de l’ordre de $10^{-21}$ et une variation de longueur de quelques $10^{-18}\ \mathrm m$ sur un bras de $4\ \mathrm{km}$. Les cavités amplifient la variation de phase au prix d’une bande passante plus étroite. Dans le modèle de comptage, augmenter la puissance réduit le bruit de grenaille et augmente celui de pression de radiation. Leur égalité fixe la limite quantique standard.
