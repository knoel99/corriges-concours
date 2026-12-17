# Centrale-Supélec MP — Physique-chimie 1 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/f14f2e60bc5ba27d85f5df2b058287465cac1e5c#diff-622e65e6e99e85f8a72d700b6660092b5c3743127de537307fd7742fb7c0d6f3) |

## Présentation du sujet

L’épreuve « Centres de données » comporte 39 questions en 4 heures, calculatrice autorisée. La partie I étudie le refroidissement d’un composant puis d’une salle. La partie II traite de la visibilité d’un satellite, de la propagation d’une onde radio dans l’ionosphère et de la capacité d’un accumulateur lithium-ion.

## Partie I — Refroidir les centres de données, quelques solutions techniques contemporaines

## I.A – À l’échelle des composants

### Q1
#### Solution

Dans un milieu isotrope, la loi de Fourier est $\vec j_Q=-\lambda\nabla T$. La température ne dépendant ici que de $x$,

$$\boxed{\vec j_Q(x)=-\lambda T'(x)\,\vec u_x}$$

Cette densité de flux, en $\mathrm{W\,m^{-2}}$, est orientée vers les températures décroissantes.

### Q2
#### Solution

Soient $S=\pi a^2$ la section, $p=2\pi a$ son périmètre et $\Phi(x)=-\lambda S T'(x)$ la puissance conduite dans le sens de $x$ croissant. La tranche comprise entre $x$ et $x+\mathrm dx$ ne stocke ni ne produit d’énergie. Son bilan est

$$\Phi(x)-\Phi(x+\mathrm dx)-hp\bigl(T(x)-T_a\bigr)\,\mathrm dx=0$$

Au premier ordre, $\lambda S T''=hp(T-T_a)$. En posant $\delta^2=\lambda S/(hp)$, on obtient

$$\boxed{T''-\frac{T}{\delta^2}=-\frac{T_a}{\delta^2}}$$

$$\boxed{\delta=\sqrt{\frac{\lambda a}{2h}}}$$

### Q3
#### Solution

Le produit $\lambda a$ s’exprime en $\mathrm{W\,K^{-1}}$ et $h$ en $\mathrm{W\,m^{-2}\,K^{-1}}$ : leur rapport est une surface. **$\delta$ est une longueur.** Avec l’air renouvelé, on prend $h=h_r$ :

$$\delta_{\rm Si}=\sqrt{\frac{148\times10^{-3}}{2\times300}}\ \mathrm m$$

$$\boxed{\delta_{\rm Si}\simeq1{,}57\ \mathrm{cm}}$$

### Q4
#### Solution

Le contact parfait avec le composant impose

$$\boxed{T(0)=T_d}$$

La puissance arrivant par conduction au disque terminal ressort par échange avec l’air. En divisant par l’aire de ce disque :

$$\boxed{-\lambda T'(b)=h\bigl(T(b)-T_a\bigr)}$$

La face terminale n’est ni thermostatée à $T_a$, ni calorifugée.

### Q5
#### Solution

L’écart $\theta=T-T_a$ vérifie $\theta''=\theta/\delta^2$. Si $b\gg\delta$, on assimile l’ailette à une ailette semi-infinie ; la solution bornée à l’infini ne contient pas de terme en $\exp(x/\delta)$. La condition à la base donne

$$\boxed{T(x)\simeq T_a+(T_d-T_a)e^{-x/\delta}}$$

En fonction de $X=x/b$, le profil normalisé est donc $\exp[-(b/\delta)X]$. Il part de 1 et décroît sur une fraction de la longueur de l’ordre de $\delta/b$.

La figure 2 donne une ordonnée d’environ $0{,}37$ à $X=0{,}2$ pour $b/\delta=5$, et à $X=0{,}1$ pour $b/\delta=10$. Dans les deux cas, cela concorde avec la valeur prédite $e^{-1}$.

### Q6
#### Solution

À matériau, $a$ et $h$ fixés, lorsque $b/\delta$ tend vers zéro par diminution de $b$, l’ailette devient pratiquement isotherme à $T_d$.

La puissance évacuée est alors $h(S+pb)(T_d-T_a)$. La surface latérale $pb$ tend vers zéro, mais le disque terminal conserve son aire $S$. Ainsi,

$$\boxed{\lim_{b\to0}R_{\rm th}=\frac{1}{h\pi a^2}\simeq1{,}06\times10^3\ \mathrm{K\,W^{-1}}}$$

Cette résistance d’échange ne dépend pas de $\lambda$ et correspond au plateau commun de la figure 3. Il s’agit de la limite formelle de l’abaque : pour $a\ll b\ll\delta$, l’ailette peut déjà être presque isotherme sans que sa surface latérale soit négligeable.

### Q7
#### Solution

Toute la puissance cédée à l’air entre par la base. D’après Q5, $\mathcal P=-\lambda S T'(0)\simeq\lambda S(T_d-T_a)/\delta$. Par conséquent,

$$\boxed{R_{\rm th,\infty}=\frac{\delta}{\lambda\pi a^2}}$$

Pour le silicium ventilé, **$R_{\rm th,\infty}\simeq33{,}8\ \mathrm{K\,W^{-1}}$**. Un allongement loin de la base n’ajoute pratiquement que de la surface à température $T_a$.

### Q8
#### Solution

Pour l’aluminium à $b=2\ \mathrm{cm}$, on a $\delta_{\rm Al}\simeq1{,}99\ \mathrm{cm}$, donc $b/\delta_{\rm Al}\simeq1$. Sur la figure 3, la courbe de l’aluminium donne alors environ $35\ \mathrm{K\,W^{-1}}$, pour un plateau proche de $27\ \mathrm{K\,W^{-1}}$.

Pour le silicium et l’acier à la même longueur, les abscisses sont voisines de $1{,}3$ et $2{,}2$, et les résistances lues valent environ $40$ et $60\ \mathrm{K\,W^{-1}}$.

Pour vérifier la lecture et comparer les matériaux à longueur égale, posons $s=b/\delta$ et $\beta=h\delta/\lambda$. La solution vérifiant la condition terminale est proportionnelle, pour $T-T_a$, à $\cosh((b-x)/\delta)+\beta\sinh((b-x)/\delta)$. Le rapport de l’écart de température à la base à la puissance $-\lambda ST'(0)$ donne

$$R_{\rm th}(b)=R_{\rm th,\infty}\frac{1+\beta\tanh s}{\tanh s+\beta}$$

À $b=2\ \mathrm{cm}$, on obtient :

| Matériau | $\delta$ (cm) | $R_{\rm th}(b)$ ($\mathrm{K\,W^{-1}}$) |
|---|---:|---:|
| Aluminium | 1,99 | 34,5 |
| Silicium | 1,57 | 39,1 |
| Acier | 0,913 | 59,4 |

**L’aluminium offre la plus faible résistance.** La longueur retenue est voisine de $\delta_{\rm Al}$ : à température de base fixée, elle évacue déjà environ 77 % de la puissance d’une ailette infinie. C’est un compromis entre encombrement et puissance, non un optimum absolu.

Pour $N$ ailettes identiques et indépendantes en parallèle, avec $T_a<60\,^\circ\mathrm C$, il faut

$$\boxed{N\geq\left\lceil\frac{(200\ \mathrm W)R_{\rm th}(b)}{60\,^\circ\mathrm C-T_a}\right\rceil}$$

$T_a$ n’est pas fixé en I.A. **Pour un air à $35\,^\circ\mathrm C$**, valeur limite de salle envisagée en I.B, cela donne **environ 276 ailettes**. Ce grand nombre suppose un répartiteur de chaleur et une circulation d’air suffisante entre les ailettes ; accoler les ailettes sans maintenir la ventilation ne conserverait pas la valeur de $h$.

## I.B – À l’échelle des locaux

### Q9
#### Solution

Le COP frigorifique est le rapport de l’énergie extraite à l’énergie électrique consommée. En négligeant les autres apports thermiques, il faut donc acheter $100/3\ \mathrm{kW\,h}$ par jour. Le coût annuel est

$$\boxed{C_0=365\times\frac{100}{3}\times0{,}17\ \text{euros}\simeq2{,}07\times10^3\ \text{euros}}$$

### Q10
#### Solution

Assimilons l’air sec à un mélange molaire d’environ 80 % de diazote et 20 % de dioxygène, soit $M_{\rm air}\simeq28{,}8\ \mathrm{g\,mol^{-1}}$. Avec $p_{\rm atm}\simeq1{,}013\times10^5\ \mathrm{Pa}$ et $T_{\max}=308{,}15\ \mathrm K$, la loi des gaz parfaits donne

$$\boxed{\rho_{\rm air}=\frac{p_{\rm atm}M_{\rm air}}{RT_{\max}}\simeq1{,}14\ \mathrm{kg\,m^{-3}}}$$

Le débit de volume vaut $830/3600\ \mathrm{m^3\,s^{-1}}$, d’où

$$\boxed{D_m=\rho_{\rm air}D_v\simeq0{,}263\ \mathrm{kg\,s^{-1}}}$$

### Q11
#### Solution

On suppose la salle bien brassée, les apports autres que ceux des serveurs négligeables et la puissance des serveurs constante : $P_s=(100/24)\ \mathrm{kW}$. L’air entre à $T_{\rm ext}$ et sort à la température de la salle. Sa capacité thermique massique à pression constante vaut $c_p=7R/(2M_{\rm air})\simeq1{,}01\times10^3\ \mathrm{J\,kg^{-1}\,K^{-1}}$. À la limite de fonctionnement, $P_s=D_m c_p(T_{\max}-T_{\rm ext})$. Le free-cooling suffit pour

$$\boxed{T_{\rm ext}\leq T_* = T_{\max}-\frac{P_s}{D_m c_p}\simeq19{,}3\,^\circ\mathrm C}$$

Dissiper aussi les $60\ \mathrm W$ du ventilateur dans la pièce abaisserait ce seuil d’environ $0{,}2\,^\circ\mathrm C$.

La période utile est l’ensemble des heures sous le seuil. Une journée dont le maximum est inférieur à $T_*$ compte en entier ; une journée dont le minimum le dépasse ne compte pas. Pour les journées mixtes, un modèle de montée et de descente linéaires entre les deux extrêmes donne la fraction $(T_*-T_{\min})/(T_{\max,\rm jour}-T_{\min})$.

La lecture des deux courbes de la figure 4 donne un fonctionnement presque continu de novembre à mars, fréquent en avril, mai et octobre, et surtout limité à quelques heures fraîches de juin à septembre. En additionnant les fractions de journée estimées sur les courbes, on obtient environ **234 journées équivalentes**, soit $H\simeq5{,}6\times10^3\ \mathrm h$ sur l’année.

Si $H$ est le nombre annuel d’heures ainsi comptées, chaque heure de free-cooling substitue $0{,}060\ \mathrm{kW}$ à $P_s/3\simeq1{,}389\ \mathrm{kW}$ de consommation électrique. Le gain est

$$\boxed{G\simeq0{,}226\,H\ \text{euros par an}}$$

Cela représente **5,42 € par jour complet** de free-cooling, soit **environ 1 300 € sur l’année 2021** avec ce modèle.

## Partie II — Délocaliser les centres de données, une solution d’avenir ?

## II.A – De la difficulté d’une communication directe

### Q12
#### Solution

La gravitation est radiale. Pour un mouvement circulaire de rayon $r=R_T+h$, la projection tangentielle du principe fondamental de la dynamique donne $m_S r\ddot\theta=0$. La vitesse angulaire est donc constante, ainsi que la norme $r|\dot\theta|$ de la vitesse : **le mouvement est uniforme**.

### Q13
#### Solution

La composante radiale de l’accélération est $-v_0^2/r$. En l’identifiant à l’accélération gravitationnelle $-GM_T/r^2$, on trouve

$$\boxed{v_0=\sqrt{\frac{GM_T}{R_T+h}}}$$

### Q14
#### Solution

Le rayon orbital vaut $7{,}05\times10^6\ \mathrm m$. La formule précédente donne **$v_0\simeq7{,}52\ \mathrm{km\,s^{-1}}$**. La période est la circonférence divisée par la vitesse :

$$\boxed{T_0=2\pi\sqrt{\frac{(R_T+h)^3}{GM_T}}\simeq5{,}89\times10^3\ \mathrm s}$$

Soit **98,2 minutes**.

### Q15
#### Solution

Considérons un passage à la verticale d’une station $A$, en négligeant la rotation terrestre et les obstacles. À l’apparition à l’horizon, la visée $AM$ est tangente à la Terre en $A$. Le triangle $OAM$ est rectangle en $A$, donc le demi-angle au centre de l’arc visible est

$$\alpha=\arccos\frac{R_T}{R_T+h}$$

Du lever au coucher, le satellite parcourt l’angle $2\alpha$ à la vitesse angulaire $v/(R_T+h)$ :

$$\Delta t_{\rm vis}=\frac{2(R_T+h)}{v}\arccos\frac{R_T}{R_T+h}$$

Pour l’ISS de l’article ($h\simeq400\ \mathrm{km}$, $v\simeq7{,}6\ \mathrm{km\,s^{-1}}$), on trouve $\alpha\simeq0{,}345\ \mathrm{rad}$ et **$\Delta t_{\rm vis}\simeq10\ \mathrm{min}$**. À $650\ \mathrm{km}$, on trouverait environ **13,5 min**. Un passage rasant ou une élévation minimale de réception raccourcissent le contact. **La vitesse orbitale seule n’impose pas une limite d’une minute** ; elle empêche en revanche une liaison permanente avec une même station.

## II.B – Communication avec les satellites relais

## II.B.1) Propagation dans le vide

### Q16
#### Solution

Les équations de Maxwell, avec les constantes du vide, sont

$$
\begin{aligned}
\nabla\cdot\vec E&=\rho/\varepsilon_0\\
\nabla\cdot\vec B&=0\\
\nabla\times\vec E&=-\partial_t\vec B\\
\nabla\times\vec B&=\mu_0\vec j+\mu_0\varepsilon_0\partial_t\vec E
\end{aligned}
$$

En l’absence de charge et de courant, le rotationnel de la loi de Faraday vaut $-\mu_0\varepsilon_0\partial_t^2\vec E$. Il vaut aussi $\nabla(\nabla\cdot\vec E)-\Delta\vec E=-\Delta\vec E$. Ainsi, avec $c=(\mu_0\varepsilon_0)^{-1/2}$,

$$\boxed{\Delta\vec E-\frac{1}{c^2}\partial_t^2\vec E=\vec 0}$$

### Q17
#### Solution

Sur le champ complexe proposé, le laplacien multiplie par $-k^2$ et la dérivée seconde temporelle par $-\omega^2$. Il vient

$$\boxed{k^2=\frac{\omega^2}{c^2}}$$

Pour la propagation vers $+x$, $k=\omega/c$. La vitesse de phase est indépendante de $\omega$ : **le vide n’est pas dispersif**.

### Q18
#### Solution

Avec la convention $\exp[i(\omega t-kx)]$, la loi de Faraday donne $\underline{\vec B}=(k/\omega)\vec u_x\times\underline{\vec E}$. Dans le vide,

$$\boxed{\underline{\vec B}(M,t)=\frac{E_0}{c}\exp[i(\omega t-kx)]\,\vec u_z}$$

## II.B.2) Propagation dans le plasma

### Q19
#### Solution

En amplitudes, le rapport de la force magnétique à la force électrique est majoré par $vB/E$. Avec $E/B\simeq c$ comme admis par l’énoncé, ce majorant est $v/c\ll1$. **Seule la force électrique est retenue** au premier ordre.

### Q20
#### Solution

La réponse harmonique d’une particule de charge $q$ vérifie $i\omega m\underline{\vec v}=q\underline{\vec E}$. On obtient

$$\boxed{\underline{\vec v}_e=\frac{ie}{m_e\omega}\underline{\vec E}}$$

$$\boxed{\underline{\vec v}_c=-\frac{ie}{m_c\omega}\underline{\vec E}}$$

Le rapport des amplitudes $v_c/v_e=m_e/m_c$ est très petit. À la même pulsation, **l’amplitude de la vitesse des cations est très inférieure à celle des électrons**.

### Q21
#### Solution

La neutralité annule la densité de charge, pas le courant : des charges opposées se déplaçant en sens contraires contribuent dans le même sens à $\vec j$. En sommant $-n_e e\underline{\vec v}_e$ et $n_c e\underline{\vec v}_c$, avec $n_c=n_e$, on obtient $\underline{\vec j}=\gamma\underline{\vec E}$, où

$$\gamma=-i\frac{n_e e^2}{\omega}\left(\frac{1}{m_e}+\frac{1}{m_c}\right)$$

$$\boxed{\gamma\simeq-i\frac{n_e e^2}{m_e\omega}}$$

### Q22
#### Solution

Le champ magnétique ne travaille pas. Avec $\underline{\vec j}_e=\gamma_e\underline{\vec E}$, la puissance volumique moyenne fournie aux électrons est

$$\langle p_e\rangle=\frac12\operatorname{Re}(\gamma_e)\,|\underline{\vec E}|^2$$

La conductivité électronique est imaginaire pure, donc **$\langle p_e\rangle=0$**. L’énergie cinétique d’oscillation est alternativement reçue et restituée ; il n’y a pas de dissipation moyenne dans ce modèle sans collisions.

### Q23
#### Solution

La neutralité donne encore $\nabla\cdot\vec E=0$, mais le courant intervient dans la loi de Maxwell-Ampère. Le double rotationnel conduit à

$$\Delta\vec E-\frac{1}{c^2}\partial_t^2\vec E=\mu_0\partial_t\vec j$$

En négligeant le courant ionique, la dynamique électronique donne $\partial_t\vec j=(n_e e^2/m_e)\vec E$. L’équation cherchée, également valable en notation complexe, est donc

$$\boxed{\partial_t^2\vec E-c^2\Delta\vec E+\frac{n_e e^2}{m_e\varepsilon_0}\vec E=\vec 0}$$

### Q24
#### Solution

Pour l’onde plane harmonique, Q23 donne $-\omega^2+c^2k^2+n_e e^2/(m_e\varepsilon_0)=0$. La relation de dispersion s’écrit

$$\boxed{k^2=\frac{\omega^2-\omega_p^2}{c^2}}$$

$$\boxed{\omega_p=\sqrt{\frac{n_e e^2}{m_e\varepsilon_0}}}$$

### Q25
#### Solution

Sous la coupure, $k^2<0$. La racine telle que $k''\leq0$ est $k=-i/\delta_p$, où l’épaisseur caractéristique de pénétration en amplitude vaut

$$\boxed{\delta_p=\frac{c}{\sqrt{\omega_p^2-\omega^2}}}$$

Le facteur spatial est $e^{-x/\delta_p}$. En prenant les parties réelles de $\underline{\vec E}$ et de $\underline{\vec B}=(k/\omega)\vec u_x\times\underline{\vec E}$ :

$$\boxed{\vec E(x,t)=E_0e^{-x/\delta_p}\cos(\omega t)\,\vec u_y}$$

$$\boxed{\vec B(x,t)=\frac{E_0}{\omega\delta_p}e^{-x/\delta_p}\sin(\omega t)\,\vec u_z}$$

### Q26
#### Solution

À un instant fixé, notons $C=E_0\cos(\omega t)$ et $D=E_0\sin(\omega t)/(\omega\delta_p)$. Les deux profils sont des exponentielles signées :

| Abscisse | $0$ | $\delta_p$ | $2\delta_p$ | $x\to+\infty$ |
|---|---:|---:|---:|---:|
| $E_y$ | $C$ | $C/e$ | $C/e^2$ | $0$ |
| $B_z$ | $D$ | $D/e$ | $D/e^2$ | $0$ |

Si $Y$ désigne l’une de ces composantes et si $Y(0,t_0)$ est non nul, le profil réduit est le suivant. Le profil réel est sous l’axe si $Y(0,t_0)<0$, et confondu avec l’axe si $Y(0,t_0)=0$.

```text
Y(x,t₀)/Y(0,t₀)
  1 ●
    │╲
    │ ╲
1/e │   ╲●╲
    │       ╰──────
  0 └────┬────────────→ x/δₚ
    0    1
```

Les courbes tendent vers zéro sans oscillation spatiale. **Elles oscillent sur place** à la pulsation $\omega$, sans translation du profil. À chaque abscisse, $B_z$ est en retard d’un quart de période sur $E_y$.

### Q27
#### Solution

Le vecteur de Poynting instantané est

$$\vec\Pi=\frac{E_0^2}{2\mu_0\omega\delta_p}e^{-2x/\delta_p}\sin(2\omega t)\,\vec u_x$$

Sa moyenne temporelle est donc **$\langle\vec\Pi\rangle=\vec 0$**. Il s’agit d’une **onde évanescente**, sans progression de phase ni transport moyen d’énergie vers l’intérieur du plasma.

### Q28
#### Solution

Au-dessus de la coupure, $k$ est réel. Pour la propagation vers $+x$,

$$\boxed{k=\frac{\sqrt{\omega^2-\omega_p^2}}{c}}$$

Les champs sont en phase :

$$\boxed{\vec E=E_0\cos(\omega t-kx)\,\vec u_y}$$

$$\boxed{\vec B=\frac{kE_0}{\omega}\cos(\omega t-kx)\,\vec u_z}$$

La moyenne du carré du cosinus valant $1/2$, le flux d’énergie est dirigé vers $+x$ :

$$\boxed{\langle\vec\Pi\rangle=\frac{kE_0^2}{2\mu_0\omega}\,\vec u_x}$$

### Q29
#### Solution

La vitesse de phase est $\omega/k$. En dérivant $\omega^2=\omega_p^2+c^2k^2$, on obtient la vitesse de groupe $\mathrm d\omega/\mathrm dk=c^2 k/\omega$. Ainsi,

$$\boxed{v_\varphi=\frac{c}{\sqrt{1-\omega_p^2/\omega^2}}}$$

$$\boxed{v_g=c\sqrt{1-\omega_p^2/\omega^2}}$$

Les deux branches sont monotones et se rapprochent de l’horizontale $v/c=1$. La branche de phase diverge quand $\omega$ tend vers $\omega_p$ par valeurs supérieures, tandis que la branche de groupe part de zéro.

```text
v/c ↑  ╲
    │   ╲
    │    ╰───────────  vφ/c
  1 ├┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄
    │     ╭──────────  vg/c
    │   ╭─╯
  0 └───●─────────────→ ω/ωₚ
        1
```


| $\omega/\omega_p$ | $1^+$ (limite) | $2/\sqrt3$ | $\sqrt2$ | $+\infty$ (limite) |
|---|---:|---:|---:|---:|
| $v_\varphi/c$, décroissante | $+\infty$ | $2$ | $\sqrt2$ | $1$ par excès |
| $v_g/c$, croissante | $0$ | $1/2$ | $1/\sqrt2$ | $1$ par défaut |

**Le plasma est dispersif.** Pour toute pulsation propagative finie, $v_g<c<v_\varphi$. Une phase monochromatique ne porte pas à elle seule une information ; la vitesse de groupe d’un paquet étroit en fréquence reste inférieure à $c$.

### Q30
#### Solution

Pour rester propagative sur tout le trajet, l’onde doit avoir une fréquence supérieure à la plus grande fréquence plasma rencontrée. Pour une liaison utilisable à toute heure, il faut aussi maximiser sur les profils temporels. Si $n_{e,\max}$ désigne la densité maximale correspondante, le seuil est

$$\boxed{f_{\min}=\frac{e}{2\pi}\sqrt{\frac{n_{e,\max}}{\varepsilon_0 m_e}}}$$

Avec les constantes fournies, cela donne numériquement

$$f_{\min}\simeq8{,}98\ \mathrm{MHz}\sqrt{\frac{n_{e,\max}}{10^{12}\ \mathrm{m^{-3}}}}$$

Sur l’axe logarithmique de la figure 6, le maximum est celui du profil de jour, vers $300\ \mathrm{km}$ d’altitude. On lit $n_{e,\max}\simeq6\times10^{12}\ \mathrm{m^{-3}}$, d’où

$$\boxed{f_{\min}\simeq22\ \mathrm{MHz}}$$

Cette fréquence appartient au domaine des **ondes radio**, dans la bande HF (ondes courtes).

## II.C – Disposer d’une source d’énergie

## II.C.1) L’élément lithium

### Q31
#### Solution

Le lithium neutre, de numéro atomique 3, possède trois électrons. Sa configuration fondamentale est **$1s^2\,2s^1$**. C’est un **métal alcalin**, de la première colonne du tableau périodique.

### Q32
#### Solution

Le lithium peut céder son unique électron de valence et acquérir la configuration $1s^2$ de l’hélium. Il joue donc le rôle de **réducteur** et forme préférentiellement **$\mathrm{Li^+}$**.

## II.C.2) Obtention du lithium

### Q33
#### Solution

L’équation de dissolution est

$$\boxed{\mathrm{Li_2CO_3(s)}\rightleftharpoons 2\,\mathrm{Li^+(aq)}+\mathrm{CO_3^{2-}(aq)}}$$

### Q34
#### Solution

Soit $s$ la solubilité molaire. En assimilant les activités aux concentrations divisées par $c^\circ=1\ \mathrm{mol\,L^{-1}}$ et en négligeant les réactions secondaires du carbonate, le produit de solubilité est $K_s=4(s/c^\circ)^3$. Le rapport des solubilités molaires est celui des solubilités massiques.

Avec $T_1=293{,}15\ \mathrm K$ et $T_2=373{,}15\ \mathrm K$, la relation de Van ’t Hoff intégrée à enthalpie standard supposée constante donne

$$\ln\frac{K_s(T_2)}{K_s(T_1)}=\frac{\Delta_r H^\circ}{R}\left(\frac{1}{T_1}-\frac{1}{T_2}\right)$$

$$\boxed{\Delta_r H^\circ\simeq\frac{3R\ln(7{,}2/13{,}1)}{1/T_1-1/T_2}\simeq-20{,}4\ \mathrm{kJ\,mol^{-1}}}$$

La dissolution est **exothermique** : une augmentation de température favorise le sens de la précipitation, conformément à la diminution de solubilité observée.

## II.C.3) Accumulateur lithium-ion

### Q35
#### Solution

À l’électrode de graphite, les deux étapes formelles pendant la charge sont

$$\mathrm{Li^+}+e^-\longrightarrow\mathrm{Li}$$

$$\mathrm{Li}+\mathrm{C_6(s)}\longrightarrow\mathrm{LiC_6(s)}$$

En les additionnant, on obtient le bilan à cette électrode :

$$\boxed{\mathrm{Li^+}+e^-+\mathrm{C_6(s)}\longrightarrow\mathrm{LiC_6(s)}}$$

### Q36
#### Solution

Une mole de lithium peut être insérée pour six moles d’atomes de carbone. Pour $m=1\ \mathrm g$ de graphite :

$$\boxed{N_{\rm Li,max}=\frac{m\mathcal N_A}{6M_C}\simeq8{,}36\times10^{21}\ \text{atomes}}$$

Chaque mole de lithium libère un faraday à la décharge. Avec $M_C$ en $\mathrm{kg\,mol^{-1}}$, la charge massique maximale est $\mathcal F/(6M_C)\simeq1{,}34\times10^6\ \mathrm{C\,kg^{-1}}$. Puisque $1\ \mathrm{A\,h}=3600\ \mathrm C$ :

$$\boxed{q_m\simeq372\ \mathrm{A\,h\,kg^{-1}}\ \text{de graphite}}$$

### Q37
#### Solution

En attribuant $+\mathrm I$ au lithium et $-\mathrm{II}$ à l’oxygène, la neutralité impose $+\mathrm{III}$ au cobalt de $\mathrm{LiCoO_2}$ et $+\mathrm{IV}$ à celui de $\mathrm{CoO_2}$.

**$\mathrm{CoO_2}$ est l’oxydant et $\mathrm{LiCoO_2}$ le réducteur.** Pendant la charge, le cobalt est oxydé :

$$\boxed{\mathrm{LiCoO_2(s)}\longrightarrow\mathrm{CoO_2(s)}+\mathrm{Li^+}+e^-}$$

### Q38
#### Solution

À la décharge, le graphite lithié fournit l’électron et l’ion lithium consommés par l’oxyde de cobalt :

$$\boxed{\mathrm{LiC_6(s)}+\mathrm{CoO_2(s)}\longrightarrow\mathrm{C_6(s)}+\mathrm{LiCoO_2(s)}}$$

À la charge, la réaction est inversée :

$$\boxed{\mathrm{C_6(s)}+\mathrm{LiCoO_2(s)}\longrightarrow\mathrm{LiC_6(s)}+\mathrm{CoO_2(s)}}$$

### Q39
#### Solution

Chaque batterie en série débite les $10\ \mathrm A$. Pour une traversée de l’ombre, la capacité nécessaire est $I\Delta t=10(35/60)\ \mathrm{A\,h}\simeq5{,}83\ \mathrm{A\,h}$. À pleine utilisation du graphite :

$$\boxed{m_{\min}=\frac{I\Delta t}{q_m}\simeq15{,}7\ \mathrm g\ \text{par batterie}}$$

## Bilan

La longueur $\delta$ fixe la partie thermiquement utile d’une ailette. À l’échelle de la salle, c’est le débit d’enthalpie de l’air qui fixe le seuil de free-cooling, ici voisin de $19\,^\circ\mathrm C$. En orbite basse, la visibilité directe se compte en minutes, tandis que la traversée de l’ionosphère dépend de la **densité électronique maximale** rencontrée. Enfin, la stœchiométrie $\mathrm{LiC_6}$ relie directement la durée d’éclipse à une masse minimale de graphite.
