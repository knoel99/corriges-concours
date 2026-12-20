# Centrale-Supélec PSI — Physique-chimie 1 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | Claude Sonnet 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/8e2cd170a5cadad055ce84bc341e75e3812c9029#diff-5173bc279cccfbbd046a1bbe68eeb4a30bde0e90382a6332dd02cebb5bf2e2a3) |

## Présentation du sujet

**Le feu et l’eau** — Épreuve de 4 heures, calculatrice autorisée. Les 47 questions portent sur l’incendie de Notre-Dame de Paris : inflammation et combustion du bois, propagation d’un front thermique, oxydation et détection du plomb, puis refroidissement par l’eau et hydraulique des lances à incendie.

## Partie I — Le feu

### I.A – Démarrage d’une combustion

### Q1
#### Solution

La loi d’Arrhenius donne la constante de vitesse à la température absolue $T$ :

$$\boxed{k(T)=A\exp\left(-\frac{E_a}{RT}\right)}$$

Pour une énergie d’activation $E_a>0$ et un facteur préexponentiel $A$ supposé constant, $\mathrm d\ln k/\mathrm dT=E_a/(RT^2)>0$. Quand $T$ augmente, une plus grande fraction des rencontres entre réactifs permet de franchir la barrière d’activation. **À composition fixée, la réaction est accélérée.**

### Q2
#### Solution

**La phase gazeuse** facilite en général l’amorçage : le combustible peut se mélanger au dioxygène à l’échelle moléculaire. Pour un combustible condensé, la réaction est limitée à une interface ou nécessite la production préalable de vapeurs ou de gaz de pyrolyse.

### Q3
#### Solution

Le diamètre angulaire vaut $\alpha=(32/60)\pi/180=9{,}31\times10^{-3}\ \mathrm{rad}$. Au foyer, le disque solaire a pour rayon $r_i=f'\tan(\alpha/2)\simeq 4{,}65\times10^{-4}\ \mathrm m$. On chauffe la seule masse $\sigma\pi r_i^2$ et on suppose toute la puissance transmise absorbée :

$$\begin{aligned}
E_{\min}&=\sigma\pi r_i^2 c(232-20)\simeq 2{,}02\times10^{-2}\ \mathrm J,\\
P_{\rm reçue}&=0{,}75\times 800\times\pi r^2\simeq4{,}71\ \mathrm W.
\end{aligned}$$

$$\boxed{t_{\min}=\frac{E_{\min}}{P_{\rm reçue}}\simeq4{,}3\ \mathrm{ms}}$$

### Q4
#### Solution

**La durée réelle est plus grande** : la chaleur diffuse hors de la tache, la feuille échange avec l’air et rayonne ; l’image peut aussi être élargie par les aberrations. **Le papier noir est judicieux** car il absorbe une grande partie de la puissance lumineuse incidente.

### I.B – Combustion du bois

### Q5
#### Solution

Pour $100\ \mathrm g$ de bois, les quantités d’atomes, en moles, sont $50/12$ pour C, $6/1$ pour H et $44/16$ pour O. En divisant chacune par $50/12$, on obtient les proportions $1:1{,}44:0{,}66$. La **formule empirique** est donc :

$$\boxed{\mathrm{CH}_{1{,}44}\mathrm{O}_{0{,}66}}$$

### Q6
#### Solution

La conservation du carbone impose une mole de dioxyde de carbone, celle de l’hydrogène $0{,}72$ mole d’eau. Il faut apporter $(2+0{,}72-0{,}66)/2$ mole de dioxygène :

$$\boxed{\mathrm{CH}_{1{,}44}\mathrm O_{0{,}66}\mathrm{(s)}+1{,}03\,\mathrm{O_2(g)}
\longrightarrow \mathrm{CO_2(g)}+0{,}72\,\mathrm{H_2O(g)}}$$

### Q7
#### Solution

La masse molaire de l’unité de formule est $M=12+1{,}44+16\times0{,}66=24{,}0\ \mathrm{g\,mol^{-1}}$. Le PCI est compté positivement pour une énergie **libérée** :

$$\boxed{\Delta_r H=-M\,\mathrm{PCI}\simeq-456\ \mathrm{kJ\,mol^{-1}}}$$

La mole est ici celle de l’avancement de la réaction écrite en Q6.

### Q8
#### Solution

Par la loi de Hess, les enthalpies standard de combustion d’une mole de chacun des gaz sont :

| Réaction | $\Delta_rH^\circ$ à 298 K |
|---|---:|
| $\mathrm{CO(g)}+\tfrac12\mathrm{O_2(g)}\longrightarrow\mathrm{CO_2(g)}$ | $-393{,}5+110{,}6=-282{,}9\ \mathrm{kJ\,mol^{-1}}$ |
| $\mathrm{H_2(g)}+\tfrac12\mathrm{O_2(g)}\longrightarrow\mathrm{H_2O(g)}$ | $-241{,}8\ \mathrm{kJ\,mol^{-1}}$ |

Pour comparer **à mêmes quantités de produits qu’en Q6**, on brûle $1$ mol de CO et $0{,}72$ mol de $\mathrm H_2$. L’enthalpie vaut alors :

$$\boxed{\Delta H^\circ=-282{,}9-0{,}72\times241{,}8\simeq-457\ \mathrm{kJ}}$$

On retrouve numériquement l’énergie de Q7. Cela illustre l’importance de la combustion des gaz, sans établir leur rendement de production. Si l’on modélise au contraire la **pyrolyse sans apport d’oxygène** avec pour seuls produits CO, $\mathrm H_2$ et C solide, le bilan atomique donne $0{,}66$ mol de CO, $0{,}72$ mol de $\mathrm H_2$ et $0{,}34$ mol de C par mole de bois. Les seuls gaz libèrent alors **$361\ \mathrm{kJ}$** ; le résidu charbonneux est lui aussi combustible.

### Q9
#### Solution

Dans le modèle d’une combustion complète, sans perte et avec homogénéisation de la température, le bilan est $C_{\rm tot}(T_f-T_0)\simeq m\,\mathrm{PCI}$. D’où :

$$\boxed{T_f\simeq20\,^\circ\mathrm C+\frac{19\times10^6}{6{,}0\times10^5}\ \mathrm K\simeq52\,^\circ\mathrm C}$$

C’est une **température moyenne de la pièce**, et non celle des flammes. La combustion complète suppose aussi une quantité initiale de dioxygène suffisante dans la pièce fermée.

### I.C – Propagation de la chaleur dans le combustible

### Q10
#### Solution

- **Conduction** : transfert de proche en proche sous l’effet d’un gradient de température, sans déplacement macroscopique de matière.
- **Convection** : transport d’énergie par le mouvement d’un fluide, naturel ou forcé.
- **Rayonnement** : transfert par ondes électromagnétiques, possible à travers le vide.

### Q11
#### Solution

**La conduction** préchauffe le bois voisin au sein d’une poutre ou transmet la chaleur par une pièce en contact. **La convection** transporte les gaz chauds vers le haut ou selon les courants d’air. **Le rayonnement** des flammes et des surfaces chaudes chauffe à distance des matériaux qui ne sont pas encore au contact du feu.

### Q12
#### Solution

Notons $j=-\lambda\,\partial_xT$ la densité de flux thermique orientée selon $+x$. Le bilan d’enthalpie par unité de temps sur la tranche fixe est :

$$\mu c_p S\,\mathrm dx\,\partial_tT
=S[j(x,t)-j(x+\mathrm dx,t)]+\mu S\,\mathrm dx\,P_c.$$

Le premier terme de droite est la puissance nette reçue par conduction ; le second est la puissance de combustion. En divisant par la capacité thermique de la tranche :

$$\boxed{\partial_tT=D\,\partial_x^2T+\kappa}$$

$$\begin{aligned}
D&=\frac{\lambda}{\mu c_p}=1{,}0\times10^{-7}\ \mathrm{m^2\,s^{-1}},\\
\kappa&=\frac{P_c}{c_p}=2{,}0\ \mathrm{K\,s^{-1}}.
\end{aligned}$$

### Q13
#### Solution

Dans le bois inaltéré, il n’y a pas de dégagement local de chaleur. Le même bilan donne :

$$\boxed{\partial_tT=D\,\partial_x^2T}$$

### Q14
#### Solution

Sur $L=0{,}10\ \mathrm m$, le temps diffusif vaut :

$$\boxed{\tau_d\sim\frac{L^2}{D}=10^5\ \mathrm s\simeq28\ \mathrm h}$$

Pour une masse $m$ de bois, le rapport de l’énergie de combustion $m\,\mathrm{PCI}$ à la puissance $mP_c$ donne une échelle énergétique de combustion $\tau_c\sim\mathrm{PCI}/P_c\simeq4{,}8\times10^3\ \mathrm s$, soit **de l’ordre de l’heure**. Le temps local d’échauffement de $T_i$ à $T_c$ par la source seule serait encore plus court : $(T_c-T_i)/\kappa=100\ \mathrm s$. La diffusion sur dix centimètres n’est pas rapide devant l’évolution du combustible : **l’approximation quasi stationnaire n’est pas justifiée**.

### Q15
#### Solution

Un point de profil fixé, donc de $u$ fixé, vérifie $x=ct+u$. **$c$ est la célérité de translation du profil thermique et de ses deux frontières, vers les $x$ croissants.**

### Q16
#### Solution

On a $\partial_t T=-c\theta'$ et $\partial_x^2 T=\theta''$. En posant $w=\theta'$ :

$$\begin{aligned}
Dw'+cw&=0 &&\text{dans la zone inaltérée},\\
Dw'+cw&=-\kappa &&\text{dans la zone en combustion}.
\end{aligned}$$

### Q17
#### Solution

La solution homogène pour $w$ est proportionnelle à $\exp(-cu/D)$ ; une solution particulière en combustion est $w=-\kappa/c$. Une intégration et l’hypothèse d’isothermie de la zone brûlée donnent :

$$\begin{aligned}
\theta_1(u)&=a_1 &&(u<u_1),\\
\theta_2(u)&=a_2+b_2e^{-cu/D}-\frac{\kappa}{c}u &&(u_1<u<u_2),\\
\theta_3(u)&=a_3+b_3e^{-cu/D} &&(u>u_2).
\end{aligned}$$

Ici $u_j=x_j(t)-ct$ est constant pour chaque frontière.

### Q18
#### Solution

La zone brûlée est à $T_c$. Du côté inaltéré, $c>0$ et l’exponentielle tend vers zéro pour $u\to+\infty$, où la température est imposée :

$$\boxed{a_1=T_c=720\ \mathrm K,\qquad a_3=T_\infty=320\ \mathrm K}$$

### Q19
#### Solution

```text
θ
Tc  ─────────●──╮
                ╲
Ti               ●
                  ╲__
                     ╰────────
T∞  ·····························
             u1  u2                 u →
```

Le plateau se raccorde avec une tangente horizontale à la partie décroissante, **concave** jusqu’à $u_2$. En effet, la pente dans la zone de combustion est $\theta'_2=(\kappa/c)[e^{-c(u-u_1)/D}-1]$. Après le passage par $T_i$, le profil est **exponentiel, décroissant et convexe**, asymptote à $T_\infty$. La pente est continue en $u_2$.

### Q20
#### Solution

La température est continue et prend les valeurs de front imposées :

$$\begin{aligned}
\theta_2(u_1)&=T_c,\\
\theta_2(u_2)&=T_i,\\
\theta_3(u_2)&=T_i.
\end{aligned}$$

Le flux conductif est continu, faute de source surfacique aux frontières. Comme $\lambda$ est identique de part et d’autre :

$$\begin{aligned}
\theta'_2(u_1)&=0,\\
\theta'_2(u_2)&=\theta'_3(u_2).
\end{aligned}$$

Ces **conditions de raccordement** fixent les constantes du profil et imposent la compatibilité entre la largeur de la zone de combustion et la célérité, à une translation de l’origine près.

### Q21
#### Solution

Posons $X=c^2(T_i-T_\infty)/(\kappa D)$. Le rapport $(T_c-T_\infty)/(T_i-T_\infty)$ vaut $2$. On cherche l’intersection de $y=\ln(1-X)$ avec la droite $y=-2X$. Outre $X=0$, exclu car $c>0$, on trouve $X\simeq0{,}797$ :

$$\boxed{c=\sqrt{\frac{\kappa D X}{T_i-T_\infty}}\simeq2{,}8\times10^{-5}\ \mathrm{m\,s^{-1}}}$$

**Le front avance d’environ dix centimètres par heure** dans ce modèle de diffusion longitudinale. Cette vitesse est très faible : la conduction seule ne peut pas expliquer la rapidité de propagation d’un incendie réel, qui tient surtout à la convection et au rayonnement (Q11).

### Q22
#### Solution

En négligeant le transitoire initial et les effets d’extrémité, la frontière de fin de combustion parcourt $L=1\ \mathrm m$ en :

$$\boxed{\Delta t\simeq\frac{L}{c}\simeq3{,}5\times10^4\ \mathrm s\simeq9{,}8\ \mathrm h}$$

## Partie II — Le plomb

### II.A – L’élément plomb – Oxydation du plomb

### Q23
#### Solution

Une maille cubique à faces centrées contient $8/8+6/2=4$ atomes. Sa masse est $4M_{\rm Pb}/N_A$ et son volume $a^3$. Ainsi, avec $\rho_{\rm Pb}=11{,}35\times10^3\ \mathrm{kg\,m^{-3}}$ :

$$\boxed{a=\left(\frac{4M_{\rm Pb}}{\rho_{\rm Pb}N_A}\right)^{1/3}\simeq4{,}95\times10^{-10}\ \mathrm m}$$

### Q24
#### Solution

Sous pression atmosphérique, $327\,^\circ\mathrm C<800\,^\circ\mathrm C<1749\,^\circ\mathrm C$ : **vers $800\,^\circ\mathrm C$, le plomb métallique est liquide**, avec de la vapeur possible par évaporation. Il peut rester solide dans des zones plus froides. Le seul dépassement de $800\,^\circ\mathrm C$ n’établit pas que la température d’ébullition ait été atteinte.

### Q25
#### Solution

Avec le coefficient de $\mathrm O_2$ fixé à l’unité :

$$\begin{aligned}
2\,\mathrm{Pb(s)}+\mathrm{O_2(g)}&\rightleftharpoons2\,\mathrm{PbO(s)},\\
\tfrac32\,\mathrm{Pb(s)}+\mathrm{O_2(g)}&\rightleftharpoons\tfrac12\,\mathrm{Pb_3O_4(s)},\\
\mathrm{Pb(s)}+\mathrm{O_2(g)}&\rightleftharpoons\mathrm{PbO_2(s)}.
\end{aligned}$$

### Q26
#### Solution

L’oxygène étant au nombre d’oxydation $-\mathrm{II}$, le plomb est **$+\mathrm{II}$ dans PbO** et **$+\mathrm{IV}$ dans $\mathrm{PbO_2}$**. Dans $\mathrm{Pb_3O_4}$, la moyenne est $+8/3$. C’est un **oxyde mixte**, correspondant à deux Pb(II) et un Pb(IV) par unité de formule.

### Q27
#### Solution

Pour la première réaction de Q25, les données donnent :

$$\begin{aligned}
\Delta_rH^\circ&=2(-218{,}0)=-436{,}0\ \mathrm{kJ\,mol^{-1}},\\
\Delta_rS^\circ&=2(66{,}5)-2(64{,}5)-205{,}0=-201{,}0\ \mathrm{J\,mol^{-1}\,K^{-1}},\\
\Delta_rG^\circ(298)&=\Delta_rH^\circ-298\,\Delta_rS^\circ\simeq-376{,}1\ \mathrm{kJ\,mol^{-1}}.
\end{aligned}$$

$$\boxed{K^\circ(298)=\exp\left(-\frac{\Delta_rG^\circ}{R\,298}\right)\simeq9\times10^{65}}$$

### Q28
#### Solution

Pour chaque équilibre, on compte trois espèces, une réaction indépendante et trois phases : deux solides purs et la phase gazeuse. La variance du système réactif Pb–O est **$v=3-1+2-3=1$**. À $T$ fixée, la coexistence impose donc $P_{\mathrm O_2}$.

Le quotient réactionnel vaut $P^\circ/P_{\mathrm O_2}$. Une diminution de $P_{\mathrm O_2}$ à partir de l’équilibre rend ce quotient supérieur à $K^\circ$ : **le sens inverse, celui de la réduction de l’oxyde, est favorisé**.

### Q29
#### Solution

À la frontière Pb/PbO, $K^\circ=P^\circ/P_{\mathrm O_2,eq}$. L’ordonnée du diagramme est donc $y_{\rm eq}=-RT\ln K^\circ$. À $298\ \mathrm K$, l’ordonnée à lire sur cette frontière est voisine de $-3{,}8\times10^2\ \mathrm{kJ\,mol^{-1}}$ ; la droite restituée par Q27 donne $-376{,}1\ \mathrm{kJ\,mol^{-1}}$. On retrouve **$K^\circ=\exp[-y_{\rm eq}/(RT)]\sim10^{66}$**.

### Q30
#### Solution

À $500\,^\circ\mathrm C$, soit $773\ \mathrm K$, dans l’air usuel avec $P_{\mathrm O_2}\simeq0{,}21\ \mathrm{bar}$, l’ordonnée est $RT\ln(0{,}21)\simeq-10\ \mathrm{kJ\,mol^{-1}}$. On se situe dans le **domaine de PbO**, oxyde jaune qui peut être transporté en particules.

En particulier, pour $6\,\mathrm{PbO}+\mathrm O_2\rightleftharpoons2\,\mathrm{Pb_3O_4}$, la limite calculée vaut $-130+0{,}182\times773\simeq+11\ \mathrm{kJ\,mol^{-1}}$, au-dessus du point considéré. Cette conclusion est une **prévision d’équilibre en atmosphère ordinaire** : la température seule ne fixe pas le potentiel d’oxygène ni la composition de particules hors équilibre.

### II.B – Détection du plomb

### Q31
#### Solution

Les seuils d’ionisation sont $88{,}0\ \mathrm{keV}$ pour K et $14{,}3\ \mathrm{keV}$ pour L. **À $15\ \mathrm{keV}$ on peut créer une lacune L, mais pas de lacune K** : il n’y a pas de fluorescence K. Le photon de $88\ \mathrm{keV}$ du cadmium atteint, à la précision des données, le seuil K ; **les séries K et L** peuvent être excitées, directement ou en cascade.

### Q32
#### Solution

L’énergie émise est la différence entre l’énergie initiale de l’électron et son énergie finale :

$$\begin{aligned}
E_{M\to K}&=(-3{,}0)-(-88{,}0)=85{,}0\ \mathrm{keV} &&(K_\beta),\\
E_{L\to K}&=(-14{,}3)-(-88{,}0)=73{,}7\ \mathrm{keV} &&(K_\alpha).
\end{aligned}$$

**Ce sont des rayons X**, non des photons visibles, dont l’énergie est de l’ordre de quelques électronvolts.

### Q33
#### Solution

Les pics sont étiquetés sur les deux tracés de la figure 5 :

- **spectre basse énergie** : $\mathrm{Pb}=10{,}50$, $12{,}60$ et $14{,}70\ \mathrm{keV}$, raies du groupe **L** (arrivée dans la couche L) ; les deux premières sont $L_\alpha$ et $L_\beta$ dans la nomenclature usuelle ;
- **spectre haute énergie** : $\mathrm{Pb}=74{,}20$ et $85{,}40\ \mathrm{keV}$, raies du groupe **K** : $K_\alpha$ ($L\to K$) et $K_\beta$ ($M\to K$), à moins de $1\ \%$ des $73{,}7$ et $85{,}0\ \mathrm{keV}$ de Q32. Elles exigent une excitation d’au moins $88\ \mathrm{keV}$ : source de cadmium 109.

Le tableau ne donne qu’un écart $E_M-E_L=11{,}3\ \mathrm{keV}$ pour $M\to L$ : **il ne reproduit pas les deux valeurs** $10{,}5$ et $12{,}6\ \mathrm{keV}$, qui encadrent $11{,}3\ \mathrm{keV}$. Les couches réelles comprennent plusieurs sous-couches d’énergies distinctes (nombres quantiques $\ell$ et $j$, couplage spin-orbite) ; différentes transitions entre sous-couches de M et de L donnent plusieurs raies. Le troisième pic, vers $14{,}7\ \mathrm{keV}$, est voisin de l’énergie de liaison de L ($14{,}3\ \mathrm{keV}$) : transition depuis une couche plus externe.

## Partie III — L’eau

### III.A – Extinction du feu

### Q34
#### Solution

Pour $\mathrm{H_2O(g)}\rightleftharpoons\mathrm{H_2(g)}+\tfrac12\mathrm{O_2(g)}$, on obtient $\Delta_rH^\circ=+241{,}8\ \mathrm{kJ\,mol^{-1}}$ et $\Delta_rS^\circ=130{,}5+205{,}0/2-188{,}7=44{,}3\ \mathrm{J\,mol^{-1}\,K^{-1}}$. En les supposant constantes pour cette estimation :

$$\begin{aligned}
\Delta_rG^\circ(1073\ \mathrm K)&\simeq241{,}8-0{,}0443\times1073\simeq194\ \mathrm{kJ\,mol^{-1}},\\
K^\circ(1073\ \mathrm K)&\simeq3{,}4\times10^{-10}.
\end{aligned}$$

**À $800\,^\circ\mathrm C$ sous pression ordinaire, la dissociation de l’eau est négligeable**, non rigoureusement nulle. On ne peut pas étendre cette conclusion à toute température.

### Q35
#### Solution

À pression atmosphérique, on chauffe le liquide jusqu’à $100\,^\circ\mathrm C$, on le vaporise, puis on chauffe la vapeur jusqu’à $800\,^\circ\mathrm C$ :

$$E=m\left[c_{p,\ell}(100-15)+\Delta_{\rm vap}h+c_{p,v}(800-100)\right].$$

Pour $1\ \mathrm{kg}$, les trois termes valent respectivement $0{,}355$, $2{,}257$ et $1{,}295\ \mathrm{MJ}$, soit **$E\simeq3{,}91\ \mathrm{MJ}$**.

### Q36
#### Solution

Le débit massique vaporisé est $\rho Q/3=500/(60\times3)\simeq2{,}78\ \mathrm{kg\,s^{-1}}$. En comptant l’énergie absorbée par cette fraction jusqu’à $800\,^\circ\mathrm C$ :

$$\boxed{\mathcal P\simeq\frac{\rho Q}{3}\frac{E}{m}\simeq10{,}9\ \mathrm{MW}\ \text{par lance}}$$

L’eau restant liquide peut également absorber de la chaleur, selon sa température de sortie. **Le pic de $1500\ \mathrm{MW}$ représente environ 140 fois l’estimation par lance.** L’extinction ne consiste pas à absorber instantanément toute la puissance de crête : l’action est locale et la vapeur contribue aussi à déplacer l’air.

### Q37
#### Solution

En une minute, le tiers de $500\ \mathrm L$ représente **environ $167\ \mathrm L$ d’eau liquide**, soit $167\ \mathrm{kg}$ et $n\simeq9{,}26\times10^3\ \mathrm{mol}$. Pour une vapeur assimilée à un gaz parfait à $1\ \mathrm{bar}$ :

$$\boxed{V=\frac{nRT}{P}\simeq8{,}3\times10^2\ \mathrm{m^3}\ \text{en une minute à }800\,^\circ\mathrm C}$$

Au sortir de la seule vaporisation, à $100\,^\circ\mathrm C$ et à la même pression, le volume serait **$2{,}9\times10^2\ \mathrm{m^3}$** en une minute.

### III.B – Lances à incendie

### Q38
#### Solution

On étalonne la photographie avec les dimensions de l’édifice (tours de $69\ \mathrm m$, arc-boutant de $30\ \mathrm m$). Pour le jet de premier plan, on repère l’orifice, l’angle initial $\beta$ au-dessus de l’horizontale et, si le sommet du jet est visible, sa hauteur $h$ **au-dessus de l’orifice**. En assimilant le mouvement d’une parcelle d’eau à un mouvement balistique sans frottement :

$$\boxed{V_e=\frac{\sqrt{2gh}}{\sin\beta}}$$

Si le sommet n’est pas visible, un point de coordonnées $(X,H)$ relatives à l’orifice donne plutôt :

$$H=X\tan\beta-\frac{gX^2}{2V_e^2\cos^2\beta}.$$

Une lecture approximative de la figure 6, à l’échelle des tours, donne une montée $h\simeq20\ \mathrm m$ pour un angle initial $\beta\simeq55^\circ$ :

$$\boxed{V_e\simeq\frac{\sqrt{2\times9{,}81\times20}}{\sin55^\circ}\simeq24\ \mathrm{m\,s^{-1}}}$$

C’est un ordre de grandeur, à $30\ \%$ près : de $20$ à $30\ \mathrm{m\,s^{-1}}$. Les frottements de l’air exigent une vitesse initiale plus grande pour la même hauteur : cette valeur est plutôt une borne basse. Une pression de service de $6\ \mathrm{bar}$ (Q46) ne peut guère donner plus de $\sqrt{2\times5\times10^5/10^3}\simeq32\ \mathrm{m\,s^{-1}}$. La hauteur de l’arc-boutant ne donne pas, à elle seule, la montée du jet : elle sert d’étalon.

### Q39
#### Solution

Dans le tuyau de diamètre intérieur $d=70\ \mathrm{mm}$ :

$$\boxed{V=\frac{4Q}{\pi d^2}\simeq2{,}2\ \mathrm{m\,s^{-1}}}$$

Même dirigée verticalement, cette vitesse ne permettrait qu’une montée $V^2/(2g)\simeq0{,}24\ \mathrm m$. **Le jet de portée architecturale est bien plus rapide** : $V_e\simeq24\ \mathrm{m\,s^{-1}}$ (Q38), soit environ onze fois $V$. La buse a une section de sortie $S_e$ inférieure à celle du tuyau : à débit conservé, $V_e=Q/S_e$ augmente, une partie de l’énergie de pression étant convertie en énergie cinétique. Ici $S_e=Q/V_e\simeq3{,}5\times10^{-4}\ \mathrm{m^2}$, soit un diamètre de sortie d’environ $2\ \mathrm{cm}$ pour $7\ \mathrm{cm}$ au tuyau.

### Q40
#### Solution

Bernoulli entre la pompe et la lance donne, en notant $V_p,V_l$ les vitesses aux prises de pression :

$$P_p-P_l=\rho g(z_l-z_p)+\tfrac12\rho(V_l^2-V_p^2).$$

Pour l’acheminement **jusqu’à la lance, avant la buse**, le tuyau est de section constante : les termes cinétiques se compensent. D’où :

$$\boxed{\Delta P_{\rm idéal}=\rho g\times30\simeq2{,}94\ \mathrm{bar}}$$

Si l’extrémité désigne la sortie libre **après** la buse, il faut conserver le terme $\rho(V_e^2-V_p^2)/2$ ; la pression du jet libre y est atmosphérique. La pression de service de Q46 s’entend en amont de cette sortie.

### Q41
#### Solution

$$\boxed{\mathrm{Re}=\frac{\rho Vd}{\eta}=\frac{4\rho Q}{\pi d\eta}\simeq1{,}5\times10^5}$$

Cette valeur est très supérieure au seuil de transition de quelques milliers pour un tuyau circulaire : **l’écoulement est turbulent**.

### Q42
#### Solution

$J$ a la dimension d’une pression par unité de longueur ; $\rho V^2$ a celle d’une pression. Le facteur **$f$ est sans dimension**.

### Q43
#### Solution

À $500\ \mathrm{L\,min^{-1}}$, les pertes pour $100$, $200$ et $400\ \mathrm m$ sont $0{,}55$, $1{,}1$ et $2{,}2\ \mathrm{bar}$. Leur rapport à la longueur est constant aux arrondis près : $J\simeq550\ \mathrm{Pa\,m^{-1}}$. À débit et diamètre fixés, **$f$ ne dépend donc pas de $L$** et vaut ici $2dJ/(\rho V^2)\simeq0{,}0164$.

### Q44
#### Solution

Le Reynolds demandé est proche de celui de la dernière ligne du tableau ($1500\ \mathrm{L\,min^{-1}}$, $V\simeq6{,}5\ \mathrm{m\,s^{-1}}$, $\mathrm{Re}\simeq4{,}5\times10^5$) : à $200\ \mathrm m$, la perte est de $9{,}9\ \mathrm{bar}$, soit $J\simeq4950\ \mathrm{Pa\,m^{-1}}$ et $f=2dJ/(\rho V^2)=2\times0{,}070\times4950/(10^3\times6{,}5^2)\simeq0{,}0164$. C’est la valeur de Q43 : les pertes sont proportionnelles à $Q^2$ (tripler le débit de $500$ à $1500\ \mathrm{L\,min^{-1}}$ les multiplie par neuf). On garde donc $f\simeq0{,}0164$ au Reynolds demandé. Avec le logarithme décimal de Colebrook :

$$\boxed{\frac{\varepsilon}{d}
=3{,}7\left(10^{-1/(2\sqrt f)}-\frac{2{,}51}{\mathrm{Re}\sqrt f}\right)
\simeq3{,}2\times10^{-4}\quad(\mathrm{Re}=5\times10^5)}$$

Soit **$\varepsilon\simeq22\ \mathrm{\mu m}$**, faible devant le diamètre. C’est une estimation : le Reynolds imposé n’est pas celui du débit de $500\ \mathrm{L\,min^{-1}}$.

### Q45
#### Solution

Pour $200\ \mathrm m$ et $500\ \mathrm{L\,min^{-1}}$, la perte régulière est $1{,}1\ \mathrm{bar}$. Dans la convention de prises de pression de Q40, avant la buse :

$$\boxed{\Delta P=\rho g(z_l-z_p)+JL\simeq2{,}94+1{,}1\simeq4{,}04\ \mathrm{bar}}$$

Des **pertes singulières** peuvent s’ajouter aux coudes, vannes, raccords et changements de section.

### Q46
#### Solution

Il faut une pression de refoulement $P_p=P_l+\Delta P\simeq10{,}04\ \mathrm{bar}$. La pompe recevant déjà l’eau à $P_{\rm entrée}=1\ \mathrm{bar}$, elle fournit une élévation de pression de $9{,}04\ \mathrm{bar}$. À rendement unité, à vitesses et altitudes comparables aux bornes de la pompe :

$$\boxed{\mathcal P_{\rm él,min}=Q(P_p-P_{\rm entrée})\simeq7{,}5\ \mathrm{kW}}$$

### Q47
#### Solution

Pour deux heures équivalentes de fonctionnement des 18 lances à plein débit :

$$\boxed{V_{\rm total}=18\times500\times120\ \mathrm L=1{,}08\times10^3\ \mathrm{m^3}}$$

C’est **environ un million de litres**, soit $1{,}08\times10^6\ \mathrm{kg}$ d’eau. Il ne faut pas appliquer le plein débit aux quinze heures de l’incendie.

## Bilan

Le PCI conduit à environ **$456\ \mathrm{kJ}$ libérés par mole d’unités de formule du bois**, tandis que le modèle de poutre prévoit une propagation longitudinale lente, d’environ **$0{,}10\ \mathrm{m\,h^{-1}}$**. Le domaine de stabilité de PbO en air chaud est cohérent avec la fumée jaune ; la fluorescence X permet d’identifier l’élément plomb. À $500\ \mathrm{L\,min^{-1}}$, la puissance thermique absorbée par l’eau vaporisée est de l’ordre de **$11\ \mathrm{MW}$ par lance**, à distinguer de la puissance mécanique à fournir à l’eau par la pompe, de l’ordre de **$7{,}5\ \mathrm{kW}$**.
