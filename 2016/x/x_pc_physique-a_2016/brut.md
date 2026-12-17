# X PC — Physique A 2016 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Le problème « Miroir à atomes » s’appuie sur l’article « L’atome devant son miroir ». Les 35 questions suivent le dispositif de sa réalisation à ses applications. Les parties I et II établissent l’origine optique de la barrière et les conditions du rebond. La partie III étudie l’attraction atome-surface et le passage quantique sous le seuil classique. La partie IV relie la diffraction des atomes à la modulation du miroir. L’épreuve dure quatre heures, sans calculatrice, avec des applications numériques à un chiffre significatif.

## I — Onde évanescente

### Q1

#### Solution

Le faisceau vient du prisme. L’angle d’incidence $i$ et l’angle de réfraction $r$ sont mesurés depuis la normale à l’interface. La loi de Snell-Descartes, avec un indice unité dans le vide, donne

$$\sin r=n\sin i$$

```text
                                  ↑ normale
                vide              │       /  rayon réfracté si i < iℓ
                                  │    /
     ─────────────────────────────●────────────────── interface
                              /   │   \
                   incident ↗   i │    ↘ réfléchi
                prisme            │
```

À la limite, le rayon réfracté serait tangent à la surface. L’angle limite vaut $i_\ell=\arcsin(1/n)$. Au-delà, il n’existe plus de rayon réfracté propagatif et la réflexion est totale.

$$\boxed{i>i_\ell}$$

Pour $n=2$, l’angle limite est **30°**.

### Q2

#### Solution

On choisit $z>0$ dans le vide et une dépendance complexe en $\exp[i(k_xx+k_zz-\omega t)]$ pour l’onde incidente. À l’interface plane, les conditions de raccordement doivent être satisfaites pour tout $x$ et tout $t$. Les phases de l’onde incidente, de l’onde réfléchie et du champ dans le vide doivent donc avoir la même dépendance tangentielle et temporelle. En particulier,

$$\boxed{k'_x=k_x}$$

### Q3

#### Solution

Avec $k=n\omega/c$ la norme du vecteur d’onde incident, la composante tangentielle vaut $k_x=k\sin i$. La dispersion dans le vide impose

$$(k'_x)^2+(k'_z)^2=\frac{\omega^2}{c^2}$$

Le remplacement de $k'_x$ par $k\sin i$ donne

$$\boxed{(k'_z)^2=k^2\left(\frac{1}{n^2}-\sin^2 i\right)}$$

### Q4

#### Solution

Le carré de $k'_z$ est négatif si $n\sin i>1$. On retrouve le domaine de réflexion totale. Avec la convention de Q2, on choisit la racine imaginaire de partie imaginaire positive pour que le champ reste borné lorsque $z$ tend vers l’infini.

$$k'_z=i\frac{\omega}{c}\sqrt{n^2\sin^2 i-1}$$

Le champ décroît en $\exp(-z/\ell)$. En notant $\lambda$ la longueur d’onde dans le vide, on obtient

$$\boxed{\ell=\frac{\lambda}{2\pi\sqrt{n^2\sin^2 i-1}}}$$

### Q5

#### Solution

Sur le domaine évanescent, $\sin i$ croît et $\ell$ décroît. La courbe part d’une asymptote verticale en $i_\ell$. Elle atteint sa valeur minimale en incidence rasante, à tangente horizontale.

$$\ell_{\min}=\frac{\lambda}{2\pi\sqrt{n^2-1}}$$

```text
     ℓ ↑     ╎╲
       │     ╎ ╲
       │     ╎  ╲___
       │     ╎      ──●
       └─────┴────────┴──→ i
             iℓ       π/2
```

Pour un indice de l’ordre de l’unité et une incidence suffisamment éloignée du seuil pour que la racine au dénominateur soit de l’ordre de l’unité, les lignes 34–37 donnent bien **une longueur de décroissance de l’ordre de $\lambda/(2\pi)$, soit $10^2\ \mathrm{nm}$**.

## II — Rebond des atomes

### Q6

#### Solution

On note $m_e$ la masse de l’électron, désignée par $m$ dans l’appendice. En négligeant l’amortissement, le mouvement relatif au noyau satisfait

$$m_e\ddot{\vec r}+m_e\omega_0^2\vec r=-e\vec E_0\cos(\omega t)$$

En régime forcé et hors résonance, la solution harmonique est

$$\vec r(t)=-\frac{e\vec E_0\cos(\omega t)}{m_e(\omega_0^2-\omega^2)}$$

Le dipôle de l’ensemble noyau-électron est $\vec p=-e\vec r$. En l’identifiant à $\varepsilon_0\alpha\vec E$, on trouve

$$\boxed{\alpha(\omega)=\frac{e^2}{\varepsilon_0m_e(\omega_0^2-\omega^2)}}$$

Le rapport $p/(\varepsilon_0 E)$ a l’unité **$\mathrm{m^3}$** puisque $p$ s’exprime en $\mathrm{C\,m}$ et $\varepsilon_0 E$ en $\mathrm{C\,m^{-2}}$.

### Q7

#### Solution

Le terme d’interaction d’un dipôle instantané avec le champ est $-\vec p(t)\cdot\vec E(t)$. En utilisant le régime forcé de Q6, on obtient

$$-\vec p(t)\cdot\vec E(t)=-\varepsilon_0\alpha|\vec E_0|^2\cos^2(\omega t)$$

La moyenne temporelle de $\cos^2(\omega t)$ sur une période vaut $1/2$. Le terme moyen est donc celui de la ligne 234.

$$\boxed{U=-\frac12\varepsilon_0\alpha|\vec E_0|^2}$$

Pour la force mécanique, la dérivée spatiale s’effectue à moment dipolaire fixé, puis on substitue le dipôle induit. Avec le champ crête $\vec E_0$ de l’appendice, cette procédure donne un potentiel mécanique $-\varepsilon_0\alpha|\vec E_0|^2/4$. La suite utilise le profil spatial et la hauteur $U_0$ donnés par le sujet.

### Q8

#### Solution

Au-dessus de la résonance, $\alpha<0$ et l’énergie potentielle est positive et proportionnelle à $|\vec E_0|^2$. Cette quantité diminue lorsque $z$ augmente. On en déduit

$$\boxed{F_z=-\frac{\mathrm dU}{\mathrm dz}}$$

La dérivée est négative, donc **l’atome est repoussé vers le vide** dans le modèle dipolaire des lignes 39–44.

### Q9

#### Solution

La valeur du champ à la surface est multipliée par $\exp(-z/\ell)$ à la distance $z$. L’énergie dépend du carré du champ, d’où

$$\boxed{U(z)=U_0\exp(-2z/\ell)}$$

Pour $z\geq 0$ et $\alpha<0$, cette barrière croît à mesure que l’atome approche de la face et atteint **$U_0$ à la surface**. Sa longueur de décroissance est $\ell/2$.

### Q10

#### Solution

Le potentiel de la figure 2 à gauche est invariant par translation le long du miroir. La vitesse tangentielle est conservée et l’énergie normale incidente $E_{c,z}$ vérifie, à proximité de la surface,

$$\frac12m_{\mathrm{Rb}}\dot z^2+U(z)=E_{c,z}$$

La variation d’énergie de pesanteur sur une distance $\ell$ vaut de l’ordre de $10^{-31}\ \mathrm J$, négligeable devant la hauteur de barrière indiquée. Si $0<E_{c,z}<U_0$, la composante normale de la vitesse s’annule en

$$\boxed{z_t=\frac{\ell}{2}\ln\!\left(\frac{U_0}{E_{c,z}}\right)}$$

À cette distance positive, la force est dirigée vers les $z$ croissants. **L’atome repart vers le vide**. Pour l’arrivée verticale décrite dans l’article, l’énergie normale est toute l’énergie cinétique incidente.

### Q11

#### Solution

La masse d’un atome de rubidium vaut

$$m_{\mathrm{Rb}}=\frac{M}{N_A}$$

Elle est de l’ordre de $10^{-25}\ \mathrm{kg}$ avec les données du sujet. Pour une énergie cinétique égale à $U_0$, la vitesse vaut

$$v_*=\sqrt{\frac{2U_0}{m_{\mathrm{Rb}}}}$$

Avec $U_0\simeq 10^{-25}\ \mathrm J$, **$v_*\simeq 1\ \mathrm{m\,s^{-1}}$**, en accord avec les lignes 53–55.

### Q12

#### Solution

L’équipartition pour un gaz classique à température $T$ donne une énergie cinétique moyenne de $3k_BT/2$ par atome. La vitesse quadratique moyenne est donc

$$v_{\rm rms}=\sqrt{\frac{3k_BT}{m_{\mathrm{Rb}}}}$$

À température ambiante, avec $T\simeq 3\times 10^2\ \mathrm K$, **$v_{\rm rms}\simeq 3\times10^2\ \mathrm{m\,s^{-1}}$**, conformément aux lignes 55–57.

### Q13

#### Solution

Si $\beta$ est l’angle entre la vitesse et le plan du miroir, la composante normale incidente en valeur absolue vaut $v\sin\beta$. La condition de rebond de Q10 devient

$$\boxed{\sin\beta<\frac{v_*}{v}}$$

À la vitesse thermique ambiante, l’angle maximal est $\arcsin(v_*/v)$. Les expressions littérales des Q11 et Q12 donnent **environ $5\times10^{-3}\ \mathrm{rad}$, soit $0{,}3^\circ$**, par rapport au plan. L’autre possibilité est de refroidir les atomes puis de limiter leur hauteur de chute, de manière à rester sous le seuil normal même pour une arrivée presque perpendiculaire.

### Q14

#### Solution

Pour $N$ atomes dans une sphère de diamètre $D$, la densité volumique moyenne est

$$n_{\text{piège}}=\frac{6N}{\pi D^3}$$

Avec $N=10^8$ et $D=1\ \mathrm{mm}$, **$n_{\text{piège}}\simeq 2\times 10^{17}\ \mathrm{m^{-3}}$**. Pour l’air ambiant supposé parfait,

$$n_{\rm air}=\frac{P_{\rm air}}{k_BT_{\rm air}}$$

À $P_{\rm air}\simeq10^5\ \mathrm{Pa}$ et $T_{\rm air}\simeq3\times10^2\ \mathrm K$, **$n_{\rm air}\simeq 3\times10^{25}\ \mathrm{m^{-3}}$**. Le nuage est environ huit ordres de grandeur moins dense que l’air.

### Q15

#### Solution

Dans le modèle du gaz parfait, la pression associée au nuage à $T\simeq 10\ \mu\mathrm K$ vaut

$$P_{\text{piège}}=n_{\text{piège}}k_BT$$

On obtient **$P_{\text{piège}}\simeq 2\times10^{-11}\ \mathrm{Pa}$**. Une enceinte à vide poussé est nécessaire pour qu’un atome ait une faible probabilité de collision avec le gaz résiduel pendant le piégeage et le rebond. La pression calculée est celle du gaz froid de rubidium.

### Q16

#### Solution

En prenant une vitesse verticale initiale négligeable, la conservation de l’énergie pendant la chute libre sur une hauteur $h$ donne

$$v_{\rm chute}=\sqrt{2gh}$$

Pour $h\simeq 1\ \mathrm{cm}$, **$v_{\rm chute}\simeq0{,}4\ \mathrm{m\,s^{-1}}$**, cohérent avec l’estimation de $0{,}5\ \mathrm{m\,s^{-1}}$ de l’article. La vitesse thermique initiale selon la verticale, $\sqrt{k_BT/m_{\mathrm{Rb}}}$, est de l’ordre de $3\times10^{-2}\ \mathrm{m\,s^{-1}}$ à $10\ \mu\mathrm K$.

## III — Interaction d’un atome avec une surface diélectrique

### Q17

#### Solution

Un dipôle est représenté par deux charges opposées voisines. Le moment dipolaire pointe de la charge négative vers la charge positive. Les lignes de champ sortent de la charge positive et entrent dans la charge négative, avec symétrie de révolution autour de l’axe des charges.

```text
                   .──────→──────.
                ↗                   ↘
     ←─────── (+q) ───────→─────── (−q) ←───────
                ↘                   ↗
                   '──────→──────'
```

Dans le plan médiateur, les composantes des deux champs perpendiculaires à l’axe se compensent et les composantes axiales s’additionnent. **Le champ y est opposé au moment dipolaire**.

### Q18

#### Solution

Le dipôle réel parallèle à la paroi est dans le plan médiateur de son image. L’image a un moment opposé à celui du dipôle réel. D’après Q17, son champ au niveau du dipôle réel est donc parallèle au moment de celui-ci.

Si les charges du dipôle image sont séparées d’une distance $d$, le champ dans son plan médiateur à une distance $r$ du centre est proportionnel à $d/(r^2+d^2/4)^{3/2}$ par projection des deux champs coulombiens. À l’ordre dipolaire, il décroît donc en $1/r^3$. Ici la distance entre le dipôle et son image vaut $2z$. Le couplage $-\vec p\cdot\vec E_{\rm image}$ est négatif et proportionnel à $-1/z^3$.

L’énergie due à la polarisation linéaire de la paroi est la moitié de ce couplage, car le champ image croît linéairement pendant l’établissement du dipôle. Le facteur change le coefficient, et le modèle donne

$$\boxed{U_{\rm vdW}(z)=-\frac{A}{z^3}}$$

L’énergie décroît lorsque le dipôle approche de la paroi. **La force est attractive**. Pour un dipôle fluctuant, le champ image suit le moment instantané dans l’approximation de Q19. Le couplage est quadratique en ce moment et subsiste en moyenne.

### Q19

#### Solution

La perturbation électromagnétique se propage à la vitesse $c$ dans le vide. Un aller-retour entre l’atome et la paroi dure de l’ordre de $2z/c$. On peut assimiler le dipôle à un dipôle instantanément figé si cette durée est petite devant le temps caractéristique de fluctuation $\nu^{-1}$.

$$\frac{2z}{c}\ll\frac{1}{\nu}$$

On retrouve, à un facteur géométrique près, **la condition $z\ll\lambda_{\rm opt}$**, avec $\lambda_{\rm opt}=c/\nu$.

### Q20

#### Solution

La longueur d’onde du laser, proche d’une résonance, fournit l’échelle optique. Avec $z$ de l’ordre de $10^2\ \mathrm{nm}$ aux lignes 83–86 et $\lambda\simeq 780\ \mathrm{nm}$, le rapport $z/\lambda$ est de l’ordre de **$0{,}1$**. Au sommet mentionné aux lignes 119–121, il est d’environ **$0{,}06$**. La distance est bien inférieure à la longueur d’onde au sens de l’ordre de grandeur du texte. La séparation d’échelles reste modeste pour une approximation quantitative sans retard.

### Q21

#### Solution

L’attraction de van der Waals correspond à **$A>0$**. On définit

$$V(z)=U_0e^{-2z/\ell}-\frac{A}{z^3}$$

À courte distance, le terme dipolaire tend vers $U_0$ et le terme attractif diverge. À grande distance, l’exponentielle décroît plus vite que l’inverse du cube. Dans le modèle,

$$\lim_{z\to0^+}V(z)=-\infty$$

$$V(z)\underset{z\to+\infty}{\sim}-\frac{A}{z^3}$$

**Le potentiel tend vers zéro par valeurs négatives à grande distance.**

### Q22

#### Solution

$A$ a la dimension du produit d’une énergie par une longueur au cube. On peut donc choisir

$$\boxed{\delta=\frac{A}{U_0\ell^3}}$$

Pour $x=z/\ell$, le potentiel réduit devient

$$\frac{V(z)}{U_0}=e^{-2x}-\frac{\delta}{x^3}$$

### Q23

#### Solution

On note $u(x)=V(\ell x)/U_0$. Sa dérivée se met sous la forme

$$u'(x)=\frac{3}{x^4}\left(\delta-\frac{2}{3}x^4e^{-2x}\right)$$

La fonction $(2/3)x^4e^{-2x}$ croît jusqu’à $x=2$ puis décroît vers zéro. Son maximum vaut $(32/3)e^{-4}$. Pour $\delta\gg 1$, $u'>0$ partout. Pour $\delta\ll1$, il y a deux points stationnaires, un maximum près de la surface puis un minimum à plus grande distance. En un point stationnaire, l’expression du potentiel se réduit à

$$u(x)=e^{-2x}(1-2x/3)$$

Le maximum est positif dans la limite de faible $\delta$ et le minimum est négatif.

```text
     δ ≫ 1                        δ ≪ 1
       V/U₀ ↑                       V/U₀ ↑
            │                            │    /\  maximum
       0 ───┼──────────────→ x      0 ───┼───/──\────────────────→ x
            │         ____               │  /    \_____  ______
            │     ___/                   │ /           \/ minimum
            │ ___/                       │/
            │/
```

Avec $z_*\simeq50\ \mathrm{nm}$ pour le maximum et $\ell$ de l’ordre de $10^2\ \mathrm{nm}$, la condition stationnaire donne $\delta$ de l’ordre de $10^{-2}$. **La figure 2 à droite relève du régime de faible $\delta$**, comme l’indique aussi l’existence d’une barrière positive.

### Q24

#### Solution

Au seuil classique, l’énergie d’un atome lâché sans vitesse de l’altitude $h$ coïncide avec le sommet de la barrière. Le potentiel de surface à l’altitude initiale est négligeable. Au sommet, $z_*\ll h$, ce qui permet de négliger $m_{\mathrm{Rb}}gz_*$ devant $m_{\mathrm{Rb}}gh$. Le poids est également négligeable devant les forces de surface caractéristiques, d’échelle $U_0/\ell$. Les équations pour $A$ et pour l’abscisse $z_*$ du maximum sont

$$\boxed{U_0e^{-2z_*/\ell}-\frac{A}{z_*^3}=m_{\mathrm{Rb}}gh}$$

$$\boxed{-\frac{2U_0}{\ell}e^{-2z_*/\ell}+\frac{3A}{z_*^4}=0}$$

### Q25

#### Solution

Dans un domaine de potentiel constant $V>E_c$, l’équation de Schrödinger stationnaire impose un carré de nombre d’onde négatif.

$$k_{\rm at}^2=\frac{2m_{\mathrm{Rb}}(E_c-V)}{\hbar^2}$$

L’onde a donc une composante évanescente, comme le champ de la partie I dans le vide en réflexion totale. La décroissance de l’amplitude s’accompagne d’une décroissance du carré du module deux fois plus rapide dans l’exposant. **Une région interdite de largeur finie permet une transmission**, analogue à la réflexion totale frustrée si l’on place un deuxième milieu réfringent au-delà d’une mince lame de vide.

### Q26

#### Solution

Pour une énergie positive $E_c<V_{\max}$, les deux intersections $z_1<z_2$ de la droite d’énergie avec le voisinage du sommet délimitent la zone classiquement interdite. On remplace le sommet arrondi dans cet intervalle par un rectangle de hauteur $V_{\max}$.

```text
     V ↑             ┌───────────┐  Vmax du rectangle
       │             │    ╭─╮    │
       │             │  ╭─╯ ╰─╮  │  potentiel arrondi
    Ec │─────────────●─╯       ╰─●─────────────
       │           ╭─╯           ╰─╮
       └─────────────┬───────────┬────────────→ z
                     z₁          z₂
```

La largeur utilisée est **$a=z_2-z_1$** et la hauteur au-dessus de l’énergie incidente est **$V_{\max}-E_c$**. Le rectangle conserve l’étendue de la région interdite et surestime la hauteur du profil à l’intérieur.

### Q27

#### Solution

On note $K=-V''(z_*)>0$ la courbure en valeur absolue au maximum et $\Delta=V_{\max}-E_c$. Au voisinage immédiat de $z_*$, on utilise le développement quadratique

$$V(z)\simeq V_{\max}-\frac K2(z-z_*)^2$$

Les intersections avec le niveau $E_c$ se rapprochent en racine carrée de $\Delta$.

$$\boxed{a\simeq 2\sqrt{\frac{2\Delta}{K}}}$$

La formule de transmission donnée dans le sujet conduit alors à

$$\boxed{T\simeq\exp\!\left(-\frac{8\Delta}{\hbar}\sqrt{\frac{m_{\mathrm{Rb}}}{K}}\right)}$$

La transmission croît lorsque $E_c$ approche du sommet. En prenant un exposant de module unité pour fixer une échelle, la largeur énergétique du côté sous la barrière est de l’ordre de

$$\boxed{\Delta E_{\rm tr}\sim\frac{\hbar}{8}\sqrt{\frac{K}{m_{\mathrm{Rb}}}}}$$

Le coefficient dépend du choix du rectangle et du critère retenu. La formule fournie pour $T\ll1$ donne ici une échelle de transition.

## IV — Mesure des rugosités de surface

### Q28

#### Solution

On représente les champs par leurs amplitudes complexes avec le facteur temporel commun $e^{-i\omega t}$ omis. On suppose des couplages de même module vers le vide et des polarisations évanescentes communes, ce qui est réalisé par exemple en polarisation perpendiculaire au plan d’incidence. L’onde évanescente due au faisceau aller est

$$\boxed{\mathcal E_+(x,z)=\mathcal E_s e^{-z/\ell}e^{ik_xx}}$$

Le faisceau retour inverse $k_x$ et conserve $\ell$. La réflectivité $R$ porte sur l’intensité, si bien que le rapport des amplitudes est $\sqrt R$. En notant $\varphi$ le déphasage constant, on obtient

$$\boxed{\mathcal E_-(x,z)=\sqrt R\,\mathcal E_s e^{-z/\ell}e^{-ik_xx+i\varphi}}$$

### Q29

#### Solution

Le potentiel est proportionnel au module carré de la somme des deux champs. On obtient

$$|\mathcal E_++\mathcal E_-|^2=|\mathcal E_s|^2e^{-2z/\ell}\left[1+R+2\sqrt R\cos(2k_xx-\varphi)\right]$$

On choisit l’origine de $x$ pour absorber $\varphi$ et on incorpore le facteur $1+R$ dans $U_1$.

$$\boxed{U(x,z)=U_1e^{-2z/\ell}[1+\varepsilon\cos(2k_xx)]}$$

$$\boxed{\varepsilon=\frac{2\sqrt R}{1+R}}$$

La période est **$d=\pi/k_x$**. Comme $k_x=(2\pi/\lambda)n\sin i$, cette période vaut $\lambda/(2n\sin i)$ et l’article l’estime à environ $\lambda/2$.

### Q30

#### Solution

Sur l’équipotentielle de valeur $U_*>0$, on pose $z_*=(\ell/2)\ln(U_1/U_*)$, altitude en l’absence de modulation. La résolution de $U(x,z)=U_*$ donne

$$z(x)=z_*+\frac{\ell}{2}\ln[1+\varepsilon\cos(2k_xx)]$$

Au premier ordre pour $\varepsilon\ll1$,

$$\boxed{z(x)\simeq z_*+\frac{\ell\varepsilon}{2}\cos(2k_xx)}$$

Les courbes correspondant à plusieurs valeurs de $U_*$ sont des sinusoïdes en phase, translatées verticalement.

```text
     z ↑
       │   ╭╮        ╭╮        ╭╮
       │  ╯  ╰──────╯  ╰──────╯  ╰──
       │   ╭╮        ╭╮        ╭╮
       │  ╯  ╰──────╯  ╰──────╯  ╰──
       │   ╭╮        ╭╮        ╭╮
       │  ╯  ╰──────╯  ╰──────╯  ╰──
       └───────────────────────────→ x
           ←── d ───→
```

### Q31

#### Solution

La profondeur est mesurée entre une crête et un creux, comme le précise la légende de la figure 3. Le cosinus y prend respectivement les valeurs $1$ et $-1$. Au premier ordre,

$$\boxed{b\simeq\ell\varepsilon}$$

### Q32

#### Solution

La longueur d’onde de de Broglie associée à une quantité de mouvement de norme $p$ est $h_{\rm P}/p$, où $h_{\rm P}=2\pi\hbar$ est la constante de Planck. Pour un atome non relativiste,

$$\boxed{\lambda_{\mathrm{dB}}=\frac{2\pi\hbar}{m_{\mathrm{Rb}}v}}$$

À $v\simeq0{,}5\ \mathrm{m\,s^{-1}}$, les constantes arrondies du sujet donnent **$\lambda_{\mathrm{dB}}\simeq 10\ \mathrm{nm}$**, cohérent avec les $8\ \mathrm{nm}$ de l’article.

### Q33

#### Solution

La légende de la figure 3 donne $\varepsilon=0{,}023$. Avec l’estimation $\ell\sim\lambda/(2\pi)$, on a

$$b\sim\frac{\varepsilon\lambda}{2\pi}$$

On obtient **une profondeur de quelques nanomètres**, de l’ordre de $3\ \mathrm{nm}$, à comparer aux $8\ \mathrm{nm}$ de l’article. Pour une réflexion quasi normale, le déplacement du miroir effectif change la phase du double trajet. L’amplitude de modulation de phase vaut donc, à l’ordre de grandeur,

$$\Delta\phi_{\rm amp}\sim \frac{2\pi b}{\lambda_{\mathrm{dB}}}$$

Cette amplitude est de l’ordre de l’unité en radians. **La modulation de phase suffit pour rendre la diffraction observable**, comme l’indiquent les ordres décrits par la légende.

### Q34

#### Solution

Dans la branche de faible réflectivité de Q29, $\varepsilon\simeq 2\sqrt R$. Pour le contraste fourni dans la légende,

$$R\simeq\frac{\varepsilon^2}{4}$$

D’où **$R\simeq 10^{-4}$**, en accord avec les lignes 185–187.

### Q35

#### Solution

Pour l’incidence normale moyenne du nuage, la période $d$ quantifie la quantité de mouvement tangentielle diffractée en $p_{x,j}=j h_{\rm P}/d$. Dans une diffraction élastique, la norme de la quantité de mouvement reste celle de l’atome incident. L’angle $\theta_j$ par rapport à la normale sortante vérifie

$$\boxed{\sin\theta_j=j\frac{\lambda_{\mathrm{dB}}}{d}}$$

Les pics de la légende, en $\pm2\hbar k_x$ et $\pm4\hbar k_x$, correspondent à $j=\pm1$ et $j=\pm2$. En prenant $d\simeq\lambda/2$ et la longueur d’onde atomique indiquée dans l’article, les angles faibles valent

$$\boxed{\theta_{\pm1}\simeq\pm 2\times10^{-2}\ \mathrm{rad}}$$

$$\boxed{\theta_{\pm2}\simeq\pm 4\times10^{-2}\ \mathrm{rad}}$$

**Cela représente environ $\pm1^\circ$ et $\pm2^\circ$**. La légende indique que ces ordres ne sont pas résolus dans la mesure.

## Bilan

La réflexion totale impose un champ évanescent, dont l’intensité crée une barrière répulsive pour des atomes éclairés au-dessus de leur résonance. La vitesse normale et le maximum du potentiel déterminent le seuil classique de rebond. La position et la hauteur de ce maximum permettent de sonder l’attraction atome-surface. La diffraction des atomes donne accès à la modulation des équipotentielles, à une échelle fixée par leur longueur d’onde de de Broglie.
