# ENS de Lyon PC — Physique-chimie 2011 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |

## Présentation du sujet

L'épreuve de cinq heures porte sur la transition de spin. La physique étudie d'abord une bifurcation mécanique sur un cerceau tournant, puis compare un modèle de complexes indépendants à un modèle avec interactions. La chimie traite la synthèse d'un ligand macrocyclique, la coordination du fer, la fixation du dioxygène et le rôle des vibrations. La calculatrice est autorisée. Les deux disciplines se rédigent sur des copies distinctes.

Les 67 titres Q suivent l'ordre du sujet. Le repère imprimé figure sous chaque titre et les réponses aux subdivisions reprennent leurs lettres et leurs chiffres.

## Première partie — Physique

## I — Transition de comportement dans un système mécanique

## I.A — Préliminaires

### Q1

**I.A..1**

#### Solution

À $\Omega=0$, la vitesse du centre de la sphère vaut $a|\dot\theta|$ dans le modèle ponctuel. Le moment d'inertie propre de la sphère homogène vaut $2mb^2/5$. Si $\omega_s$ désigne sa vitesse angulaire propre, on obtient

$$\frac{E_{c,\mathrm{rot}}}{E_{c,\mathrm{trans}}}=\frac{2}{5}\left(\frac{b\omega_s}{a\dot\theta}\right)^2$$

L'approximation demande **$b\lvert\omega_s\rvert\ll a\lvert\dot\theta\rvert$** pendant le mouvement. Si $\omega_s$ est de l'ordre de $\lvert\dot\theta\rvert$, elle découle de $b\ll a$. Dans le modèle du glissement sans frottement, une sphère initialement sans rotation propre le reste.

### Q2

**I.A..2**

#### Solution

La dissipation est négligeable si **l'énergie perdue pendant une oscillation est petite devant l'énergie de l'oscillation**. Le temps d'amortissement doit donc être grand devant la période et, pour négliger la décroissance de l'amplitude sur plusieurs cycles, devant la durée d'observation.

### Q3

**I.A..3**

#### Solution

En l'absence de couple extérieur autour de $Oz$, le moment cinétique axial $J(\theta)\Omega$ est conservé. Lorsque la distance $|r|$ du mobile à l'axe varie, $J$ varie. **La vitesse $\Omega$ varie donc en général.**

### Q4

**I.A..4**

#### Solution

Un **moteur asservi en vitesse**, piloté à partir d'un capteur de rotation, applique le couple nécessaire pour maintenir $\Omega$ à la consigne. Ce couple compense la variation du moment cinétique axial due au déplacement du mobile.

## I.B — Premier potentiel mécanique

### Q5

**I.B..1**

#### Solution

La vitesse galiléenne du mobile comporte les deux composantes orthogonales $a\dot\theta\,\vec u_\theta$ et $r\Omega\,\vec u_\varphi$. Son altitude au-dessus de $O$ vaut $a(1-\cos\theta)$. À une constante près pour l'énergie du cerceau,

$$\boxed{E=\frac12 ma^2\dot\theta^2+\frac12 J(\theta)\Omega^2+mga(1-\cos\theta)}$$

### Q6

**I.B..2**

#### Solution

La liaison glissante sans frottement ne transmet aucune composante tangentielle selon $\vec u_\theta$. La force $\vec F_{1/2}$ appartient au **plan engendré par $\vec u_r$ et $\vec u_\varphi$**.

### Q7

**I.B..3**

#### Solution

**a)** La vitesse de glissement est dirigée selon $\vec u_\theta$, d'où une puissance totale nulle pour les actions réciproques de contact. Le poids est déjà compté dans $E$ et le support idéal ne fournit aucune puissance. Le couple moteur fournit

$$\boxed{\frac{\mathrm dE}{\mathrm dt}=C\Omega}$$

**b)** Le support est sur l'axe et les poids sont parallèles à l'axe. Leur moment axial est nul. Les actions internes se compensent et le moment cinétique axial vaut $J\Omega$. On a donc

$$\boxed{\frac{\mathrm d(J\Omega)}{\mathrm dt}=C}$$

### Q8

**I.B..4**

#### Solution

Puisque $\Omega$ est imposée constante, la puissance $C\Omega$ peut s'écrire comme la dérivée de $J\Omega^2$. En retranchant les deux termes du bilan de puissance, on trouve

$$\boxed{\frac{\mathrm d}{\mathrm dt}\bigl(E-J\Omega^2\bigr)=0}$$

### Q9

**I.B..5**

#### Solution

La décomposition de $\Phi^0$ donne

$$\boxed{E_c(\dot\theta)=\frac12 ma^2\dot\theta^2}$$

$$\boxed{U(\theta)=mga(1-\cos\theta)-\frac12 J(\theta)\Omega^2}$$

### Q10

**I.B..6**

#### Solution

Dans $J$, le terme $I$ est indépendant de $\theta$. En ajoutant la constante $I\Omega^2/2$ au potentiel, on choisit $U(0)=0$ et l'on obtient

$$\boxed{U(\theta)=mga(1-\cos\theta)-\frac12 ma^2\Omega^2\sin^2\theta}$$

### Q11

**I.B..7**

#### Solution

**a)** En divisant par $mga$ avec l'origine précédente,

$$\boxed{\Phi^\star(\dot\theta,\theta)=\frac12\left(\frac{\dot\theta}{\omega_0}\right)^2+1-\cos\theta-\frac12\lambda^2\sin^2\theta}$$

**b)** En comptant le temps en unités de $1/\omega_0$, le potentiel et l'équation du mouvement ne dépendent plus que de **la commande sans dimension $\lambda^2$**. Les paramètres $m$, $a$ et $g$ ne fixent plus que les échelles dimensionnées.

## I.C — Étude des positions d'équilibre relatif

### Q12

**I.C..1**

#### Solution

Posons $\ell=\lambda^2$. Les positions d'équilibre annulent

$$U^{\star\prime}(\theta)=\sin\theta(1-\ell\cos\theta)$$

Le point $\theta=0$ existe pour tout $\ell$ et sa courbure vaut $1-\ell$. Pour $\ell>1$, deux points distincts vérifient

$$\boxed{\theta_\pm=\pm\arccos(1/\ell)}$$

Leur courbure est positive et vaut $\ell\sin^2\theta_\pm$. Au seuil $\ell=1$, le potentiel vaut $(1-\cos\theta)^2/2$. Son terme dominant au voisinage de zéro est $\theta^4/8$, ce qui donne encore un minimum strict.

**L'origine est stable pour $\ell\le 1$ et instable au-delà. Les deux branches non nulles sont stables pour $\ell>1$.** Le seuil est **$\lambda_c=1$**, avec une bifurcation en fourche supercritique.

### Q13

**I.C..2**

#### Solution

Le potentiel est pair. Pour $\ell<1$, il a un seul puits, quadratique près de zéro. Au seuil, le fond du puits devient quartique. Pour $\ell>1$, il a deux puits symétriques de même profondeur, séparés par le maximum en zéro.

$$\boxed{U^\star(0)=0}$$

$$\boxed{U^\star(\theta_\pm)=-\frac{(\ell-1)^2}{2\ell}}$$

### Q14

**I.C..3**

#### Solution

En abscisse $\ell$ et en ordonnée $\theta_{\mathrm{eq}}$, les branches stables ont l'allure suivante.

| Commande | Tracé des équilibres stables |
|---|---|
| $0\le\ell\le 1$ | Segment horizontal d'ordonnée nulle |
| $\ell>1$, branche supérieure | Croît depuis zéro et tend vers $+\pi/2$ |
| $\ell>1$, branche inférieure | Décroît depuis zéro et tend vers $-\pi/2$ |

La continuation horizontale au-delà de 1 est instable et se trace en pointillé si on la représente. **La déviation apparaît continûment au seuil et le sens du déplacement peut être choisi par une perturbation arbitrairement faible.**

### Q15

**I.C..4**

#### Solution

Sur les deux branches, $1-\cos\theta_{\mathrm{eq}}=1-1/\ell$. Au voisinage de 1 par valeurs supérieures, le membre de gauche est équivalent à $\theta_{\mathrm{eq}}^2/2$ et le membre de droite à $\ell-1$. Ainsi,

$$\boxed{\theta_\pm\sim\pm\sqrt{2(\lambda^2-\lambda_c^2)}}$$

### Q16

**I.C..5**

#### Solution

Le terme de $E_1/(mga)$ qui dépend explicitement de $\lambda^2$ est $\lambda^2\sin^2\theta/2$. À angle fixé, puis en se plaçant à l'équilibre,

$$C(\ell)=\frac12\sin^2\theta_{\mathrm{eq}}$$

**Sur les branches stables, $C=0$ pour $\ell\le 1$. Pour $\ell>1$**, on a

$$\boxed{C(\ell)=\frac12(1-\ell^{-2})}$$

La courbe est continue. Sa pente selon $\ell$ passe de 0 à 1 au seuil, puis décroît, et $C$ tend vers $1/2$.

## I.D — Étude du temps caractéristique du système

### Q17

**I.D..1**

#### Solution

**a)** Pour $\lambda^2<1$, $\theta=\epsilon$ et le premier ordre non nul du potentiel est quadratique.

$$\Phi^\star=\frac{\dot\epsilon^2}{2\omega_0^2}+\frac12(1-\lambda^2)\epsilon^2+O(\epsilon^4)$$

**b)** L'oscillateur linéaire a pour pulsation $\omega_0\sqrt{1-\lambda^2}$. Il vient

$$\boxed{\frac{T}{T_0}=\frac{1}{\sqrt{1-\lambda^2}}}$$

Lorsque $\lambda$ tend vers 1 par valeurs inférieures,

$$\boxed{\frac{T}{T_0}\sim\frac{1}{\sqrt{2(1-\lambda)}}}$$

### Q18

**I.D..2**

#### Solution

**a)** Pour $\lambda^2>1$, la courbure de $U^\star$ en $\theta_\pm$ vaut $\lambda^2-\lambda^{-2}$. Ainsi,

$$\Phi^\star=U^\star(\theta_\pm)+\frac{\dot\epsilon^2}{2\omega_0^2}+\frac12(\lambda^2-\lambda^{-2})\epsilon^2+O(\epsilon^3)$$

**b)** La période linéaire est donnée par

$$\boxed{\frac{T}{T_0}=\frac{1}{\sqrt{\lambda^2-\lambda^{-2}}}}$$

Comme $\lambda^2-\lambda^{-2}\sim4(\lambda-1)$ au voisinage de $1^+$,

$$\boxed{\frac{T}{T_0}\sim\frac{1}{2\sqrt{\lambda-1}}}$$

### Q19

**I.D..3**

#### Solution

Le tracé de $T/T_0$ selon $\ell$ part de 1 à $\ell=0$ et croît jusqu'à la verticale $\ell=1$. À droite de l'asymptote, il décroît depuis $+\infty$ et tend vers zéro comme $\ell^{-1/2}$. **La période linéaire diverge des deux côtés du seuil**, où la courbure et la force de rappel linéaire s'annulent.

## I.E — Étude de la susceptibilité mécanique du système

## I.E.a — Second potentiel mécanique

### Q20

**I.E.a.1**

#### Solution

$\vec F$ est radiale par rapport à l'axe $Oz$ en projection horizontale. Son moment axial est nul et sa puissance vaut $Fa\cos\theta\,\dot\theta$. Le bilan d'énergie devient

$$\frac{\mathrm d}{\mathrm dt}\bigl(E-Fa\sin\theta\bigr)=C\Omega$$

Le même bilan de moment axial qu'en Q7 permet de soustraire $J\Omega^2$. Avec le choix d'origine de Q10,

$$\boxed{\Psi^0=E_c(\dot\theta)+W(\theta)}$$

$$\boxed{W(\theta)=mga(1-\cos\theta)-\frac12 ma^2\Omega^2\sin^2\theta-Fa\sin\theta}$$

### Q21

**I.E.a.2**

#### Solution

En divisant par $mga$, le terme de la force devient $-f\sin\theta$. Avec $\omega_0^2=g/a$,

$$\boxed{\Psi^\star=\frac12\left(\frac{\dot\theta}{\omega_0}\right)^2+1-\cos\theta-\frac12\lambda^2\sin^2\theta-f\sin\theta}$$

## I.E.b — Positions d'équilibre relatif

### Q22

**I.E.b.1**

#### Solution

La condition $W^{\star\prime}(\theta_{\mathrm{eq}})=0$ s'écrit

$$\boxed{\sin\theta_{\mathrm{eq}}(1-\lambda^2\cos\theta_{\mathrm{eq}})-f\cos\theta_{\mathrm{eq}}=0}$$

### Q23

**I.E.b.2**

#### Solution

Aux extrémités de l'intervalle de Q12, la dérivée de $W^\star$ est non nulle. Aux équilibres considérés, on peut diviser par $\cos\theta$. L'équation demandée est $\tan\theta=g(\theta)$, avec

$$\boxed{g(\theta)=\lambda^2\sin\theta+f}$$

### Q24

**I.E.b.3**

#### Solution

On trace $\tan\theta$ et la sinusoïde décalée $\ell\sin\theta+f$. De façon équivalente, les abscisses d'intersection sont celles du graphe $H(\theta)=\tan\theta-\ell\sin\theta$ avec l'horizontale d'ordonnée $f$.

Pour $\ell>1$, $H$ croît depuis $-\infty$ jusqu'à un maximum à angle négatif. Il décroît jusqu'à un minimum à angle positif, puis croît jusqu'à $+\infty$.

Le maximum et le minimum se situent aux angles $\mp\arccos(\ell^{-1/3})$ d'après l'annulation de $H'$. Si $f$ est compris strictement entre zéro et le maximum, les intersections sont dans l'ordre $\alpha_-<\alpha_0<0<\alpha_+$.

| Intervalle de $\theta$ | Allure de $W^\star$ |
|---|---|
| Avant $\alpha_-$ | décroît |
| De $\alpha_-$ à $\alpha_0$ | croît |
| De $\alpha_0$ à $\alpha_+$ | décroît |
| Après $\alpha_+$ | croît |

En effet, $W^{\star\prime}=\cos\theta\,(H-f)$. Les points extrêmes $\alpha_-$ et $\alpha_+$ sont des minima, séparés par le maximum $\alpha_0$. Pour tout angle positif, $W^\star(\theta)<W^\star(-\theta)$, puisque le seul terme impair est $-f\sin\theta$. **Le puits positif est le minimum global et le puits négatif est métastable.**

## I.E.c — Susceptibilité mécanique

### Q25

**I.E.c.1**

#### Solution

À $\lambda^2$ fixé, on dérive l'équation $\tan\alpha-\lambda^2\sin\alpha=f$ le long d'une branche régulière.

$$(\sec^2\alpha-\lambda^2\cos\alpha)\,\frac{\partial\alpha}{\partial f}=1$$

$$\boxed{K(\alpha,\lambda^2)=\frac{\cos^2\alpha}{1-\lambda^2\cos^3\alpha}}$$

### Q26

**I.E.c.2**

#### Solution

$\chi$ mesure **la réponse angulaire à une faible perturbation horizontale**, rapportée à la variation de $F/(mg)$. Sur une branche régulière, la variation d'équilibre est au premier ordre $\chi f$. Une grande valeur de $\chi$ traduit une faible raideur de rappel.

### Q27

**I.E.c.3**

#### Solution

À $f\to0^+$, sur la branche stable, $\alpha$ tend vers zéro pour $\ell<1$.

Au-dessus du seuil, la branche stable globale tend vers $\theta_+$, et la branche métastable vers $\theta_-$. Les deux ont pour cosinus limite $1/\ell$.

En dessous du seuil,

$$\boxed{\chi(\ell)=\frac1{1-\ell}}$$

Au-dessus du seuil,

$$\boxed{\chi(\ell)=\frac1{\ell^2-1}}$$

Pour $\ell=1$, $\tan\alpha-\sin\alpha\sim\alpha^3/2$. L'équilibre vérifie $\alpha\sim(2f)^{1/3}$ et **$\chi(1)=+\infty$**.

### Q28

**I.E.c.4**

#### Solution

Le graphe de $\chi$ en fonction de $\ell$ monte de 1 vers l'infini en dessous du seuil. Au-dessus du seuil, il décroît depuis l'infini vers zéro, comme $\ell^{-2}$ à grande commande.

**L'asymptote verticale $\ell=1$ traduit l'annulation de la raideur au seuil.** Les divergences sont en $(1-\ell)^{-1}$ à gauche et en $[2(\ell-1)]^{-1}$ à droite.

## II — Transition de spin

## II.A — Préliminaires

### Q29

**II.A..1**

#### Solution

Dans la figure 2, l'état BS a six électrons dans $t_{2g}$ formant trois paires. L'état HS a quatre électrons dans $t_{2g}$ et deux dans $e_g$, avec une seule paire. Avec $\Delta=E_H-E_B$, le passage à l'état HS coûte deux promotions de niveau et économise deux énergies d'appariement.

$$\boxed{\Delta E=2(\Delta-D)}$$

L'hypothèse $\Delta E>0$ revient à $\Delta>D$. Les deux états sont proches si les deux contributions se compensent presque.

### Q30

**II.A..2**

#### Solution

Il faut que **l'écart énergétique puisse être compensé par l'effet de la température**. À poids statistiques comparables, les deux populations deviennent appréciables lorsque $k_BT$ est de l'ordre de $\Delta E$. Un état HS de plus grande entropie devient favorable lorsque le gain $T\Delta S$ par composé rivalise avec le surcoût enthalpique.

### Q31

**II.A..3**

#### Solution

**La transition est envisageable pour quatre à sept électrons $d$.** Dans cette plage, on peut choisir entre peupler une orbitale $e_g$ et apparier un électron dans $t_{2g}$.

Jusqu'à trois électrons, on peut remplir $t_{2g}$ sans paire. À partir de huit, maximiser le spin ne permet plus d'épargner une paire par promotion supplémentaire vers $e_g$.

### Q32

**II.A..4**

#### Solution

Avec les projections de spin de la figure 2, les trois paires de BS donnent un moment axial nul. En HS, cinq spins sont orientés vers le haut et un vers le bas. La moyenne par composé dans ce modèle vaut

$$\boxed{\langle m\rangle(x)=4mx}$$

### Q33

**II.A..5**

#### Solution

Une **mesure magnétométrique** à température et champ fixés donne l'aimantation, d'où $x$ par étalonnage des réponses BS et HS. En champ faible, on peut mesurer la susceptibilité et corriger le fond BS pour déduire la fraction paramagnétique HS.

### Q34

**II.A..6**

#### Solution

À $T_0$ et $P_0$ imposées, pour le seul travail de pression, la chaleur reçue par $D$ est $\mathrm dU+P_0\,\mathrm dV$. La variation d'entropie de $D_0$ est l'opposé de cette chaleur divisé par $T_0$. La croissance de l'entropie totale équivaut donc à la décroissance du potentiel

$$\boxed{\Phi^0=U+P_0V-T_0S}$$

Lorsque $D$ est en équilibre thermique et mécanique avec $D_0$, ce potentiel coïncide avec **l'enthalpie libre $G$**, à minimiser par rapport à $x$.

## II.B — Enthalpie libre du mélange

### Q35

**II.B..1**

#### Solution

**a)** On choisit les $N_1$ sites BS parmi $N$. Le reste est en HS.

$$\boxed{W(x)=\binom{N}{(1-x)N}}$$

**b)** En appliquant Stirling à $N!$, $N_1!$ et $N_2!$,

$$\boxed{S_m(x)=-Nk_B\bigl[(1-x)\ln(1-x)+x\ln x\bigr]}$$

Aux extrémités, le facteur combinatoire vaut 1 et l'entropie de mélange est nulle, conformément au prolongement de $u\ln u$ en zéro.

### Q36

**II.B..2**

#### Solution

Sous l'hypothèse de contributions internes additives à composition fixée, on ajoute le terme de mélange aux deux contributions pondérées.

$$\boxed{S(x)=(1-x)S_1+xS_2+S_m(x)}$$

### Q37

**II.B..3**

#### Solution

L'interpolation linéaire de $U$ correspond à **une énergie interne d'excès nulle**. Elle s'applique si les interactions intercomplexes sont négligeables, ou si leur contribution totale est déjà la moyenne pondérée des contributions dans les deux états purs.

## II.C — Premier modèle

### Q38

**II.C..1**

#### Solution

Dans le mélange idéal, on prend aussi le volume additif, donc l'enthalpie additive à pression fixée. En retranchant $TS$ à $H$ et en divisant par $N$,

$$\boxed{g(x)=(1-x)(h_1-Ts_1)+x(h_2-Ts_2)+k_BT\bigl[(1-x)\ln(1-x)+x\ln x\bigr]}$$

### Q39

**II.C..2**

#### Solution

L'équilibre intérieur à température et pression fixées annule $g'(x)$, d'où

$$\boxed{h-Ts+k_BT\ln\frac{x}{1-x}=0}$$

### Q40

**II.C..3**

#### Solution

Pour $T>0$, la dérivée seconde est positive partout sur $]0,1[$.

$$g''(x)=\frac{k_BT}{x(1-x)}$$

Comme $g'$ va de $-\infty$ à $+\infty$ entre les deux extrémités, **le point stationnaire est unique et constitue le minimum global**.

### Q41

**II.C..4**

#### Solution

En isolant le rapport $x/(1-x)$ dans Q39, on obtient

$$\boxed{x(T)=\frac{1}{1+\exp\varphi}}$$

$$\varphi=T_h\left(\frac1T-\frac1{T_{1/2}}\right)$$

$$\boxed{T_h=\frac{h}{k_B}}$$

$$\boxed{T_{1/2}=\frac{h}{s}}$$

### Q42

**II.C..5**

#### Solution

À $T_{1/2}$, $h-Ts$ s'annule et $x=1/2$. **Les populations BS et HS sont égales** et les deux états purs ont la même enthalpie libre par composé.

### Q43

**II.C..6**

#### Solution

Sur le graphe de $x$ en fonction de $T$, la courbe part de zéro avec pente nulle, passe par $(T_{1/2},1/2)$ et s'aplatit vers

$$x_\infty=\frac{1}{1+e^{-s/k_B}}$$

**Pour $s/k_B\ge 10$, la montée est très marquée autour de $T_{1/2}$ et le plateau est pratiquement à 1.** La courbe reste croissante et continue.

### Q44

**II.C..7**

#### Solution

La pente locale provient de la dérivée de la loi de Q41.

$$x'(T_{1/2})=\frac{T_h}{4T_{1/2}^2}$$

En mesurant la largeur par les intersections de la tangente en $x=1/2$ avec les niveaux $x=0$ et $x=1$, on obtient

$$\boxed{\Delta T\simeq\frac{4T_{1/2}^2}{T_h}}$$

L'intervalle de montée est de l'ordre de $T_{1/2}^2/T_h$. Le coefficient dépend de la convention de largeur choisie.

### Q45

**II.C..8**

#### Solution

**a)** À $300\ \mathrm K$, $T>T_{1/2}$, donc $x>1/2$. **HS est majoritaire.**

**b)** La largeur de tangente de Q44 donne $T_h\simeq 4T_{1/2}^2/\Delta T$, soit environ $450\ \mathrm K$.

$$\boxed{h\simeq\frac{4k_BT_{1/2}^2}{\Delta T}}$$

$$\boxed{h\simeq3{,}9\times10^{-2}\ \mathrm{eV\ par\ composé}}$$

$$\boxed{\frac{s}{k_B}\simeq\frac{4T_{1/2}}{\Delta T}}$$

$$\boxed{\frac{s}{k_B}\simeq 3}$$

**c)** L'énergie d'ionisation de l'hydrogène vaut $E_{\mathrm{ion}}=13{,}6\ \mathrm{eV}$. Le rapport $h/E_{\mathrm{ion}}$ vaut environ $2{,}9\times10^{-3}$. **Le changement de spin demande ici une énergie environ 350 fois plus faible.**

**d.1)** À haute température, $\varphi$ tend vers $-s/k_B$, d'où

$$\boxed{\frac{s}{k_B}=\ln\frac{x_\infty}{1-x_\infty}}$$

**d.2)** La fonction est croissante. L'encadrement est $\ln 4\le s/k_B\le\ln 9$, soit

$$\boxed{\frac{s}{k_B}\in[1{,}39\,;\,2{,}20]}$$

**d.3)** Le plateau confirme une entropie de quelques $k_B$ par composé, plus faible que la valeur 3 issue de la tangente. **La condition de transition étroite $s/k_B\ge10$ de Q44 est loin d'être satisfaite** et la largeur expérimentale n'est pas définie par des seuils. Si les $200\ \mathrm K$ désignent la largeur de tangente au sens strict, les deux estimations diffèrent au sein de ce modèle.

### Q46

**II.C..9**

#### Solution

**a)** L'enthalpie par composé vaut $(1-x)h_1+xh_2$. À pression constante, la dérivation fait apparaître $h\,\mathrm dx/\mathrm dT$ en plus de la moyenne des deux capacités. En utilisant Q41,

$$\boxed{c_P=(1-x)c_{P1}+xc_{P2}+k_B\left(\frac{T_h}{T}\right)^2\frac{e^\varphi}{(1+e^\varphi)^2}}$$

**b)** Pour une conversion rapide, **un pic positif apparaît au voisinage de $T_{1/2}$**. Il se superpose à un fond qui monte de $c_{P1}$ à une valeur proche de $c_{P2}$. La contribution de conversion tend vers zéro loin de la transition.

Si $c_{P2}>c_{P1}$, alors $\mathrm dh/\mathrm dT=c_{P2}-c_{P1}>0$. On peut prendre $h$ approximativement constante dans l'expression de $x(T)$ sur l'intervalle étroit du pic.

### Q47

**II.C..10**

#### Solution

**a)** L'enthalpie est la somme de l'énergie interne et du terme de pression. Avec l'écart microscopique de Q29,

$$\boxed{h=2(\Delta-D)+Pv}$$

**b)** À paramètres microscopiques et $s$ fixés, $T_{1/2}=h/s$ croît avec la pression car $v>0$. **À température fixée, une compression favorise BS**, l'état de moindre volume. Conformément au principe de Le Chatelier, le signe se lit dans le coût enthalpique $Pv$ du passage à HS.

## II.D — Second modèle

### Q48

**II.D..1**

#### Solution

**a)** Dans le cube simple, il y a $6N/2$ paires de voisins en négligeant les bords. Dans l'approximation d'occupations indépendantes, les probabilités des paires BS–BS, HS–HS et mixtes sont respectivement $(1-x)^2$, $x^2$ et $2x(1-x)$. D'où

$$\boxed{U_J(x)=3N\bigl[J_{11}(1-x)^2+J_{22}x^2+2J_{12}x(1-x)\bigr]}$$

**b)** Dans les états purs, $U_1=U_1^0+3NJ_{11}$ et $U_2=U_2^0+3NJ_{22}$. En retranchant l'interpolation des énergies pures à $U^0+U_J$, il reste

$$\boxed{\gamma(x)=Jx(1-x)}$$

$$\boxed{J=3(2J_{12}-J_{11}-J_{22})}$$

**c)** Les énergies de paire dépendent notamment de **la distance et de l'environnement des complexes**, donc de la concentration ou de la compacité. En solution diluée, le solvant sépare les complexes et le terme d'excès peut être faible. Dans le cristal, les voisins proches interagissent et les changements de taille lors de la conversion peuvent se transmettre par le réseau.

### Q49

**II.D..2**

#### Solution

On conserve l'entropie de mélange et l'additivité du volume du premier modèle. Le terme d'excès par composé s'ajoute à $g$.

$$\boxed{g(x)=(1-x)(h_1-Ts_1)+x(h_2-Ts_2)+k_BT\bigl[(1-x)\ln(1-x)+x\ln x\bigr]+Jx(1-x)}$$

### Q50

**II.D..3**

#### Solution

L'annulation de $g'$ s'écrit

$$h-Ts+k_BT\ln\frac{x}{1-x}+J(1-2x)=0$$

En divisant par $h$, avec $s=k_B\ln A$, $Y=T/T_h$ et $\varepsilon=2T_J/T_h$, où $T_J=J/k_B$, on trouve

$$\boxed{Y\ln\frac{x}{A(1-x)}=\varepsilon x-\left(1+\frac{\varepsilon}{2}\right)}$$

### Q51

**II.D..4**

#### Solution

L'équilibre doit être un minimum local de $g$. Sa courbure vaut

$$g''(x)=\frac{k_BT}{x(1-x)}-2J$$

En un point stationnaire non dégénéré, la condition de stabilité est **$g''(x)>0$**.

Une courbure négative caractérise un maximum. Si la courbure est nulle, il faut examiner les ordres supérieurs.

### Q52

**II.D..5**

#### Solution

**a)** Dans la figure 3, en chauffant depuis la branche basse, $x$ reste faible jusqu'au repli supérieur en température $Y_+\simeq 0{,}35$, puis monte brutalement sur la branche haute. En refroidissant, il suit cette branche jusqu'au repli $Y_-\simeq0{,}30$, puis retombe sur la branche basse. **Le cycle présente une hystérésis.**

**b)** Entre les replis, les branches basse et haute correspondent à deux minima locaux de $g$. La branche intermédiaire est un maximum. Si le système reste dans son puits après l'échange du minimum global, il suit un état métastable jusqu'à la disparition de ce puits à un repli.

**c)** En abscisse $x$ et en ordonnée $g$, les profils qualitatifs sont les suivants.

| Domaine de $Y$ | Profil de $g(x)$ |
|---|---|
| $Y<0{,}30$ | Un seul minimum à faible $x$ |
| $0{,}31\le Y\le0{,}34$ | Deux puits séparés par un maximum, avec un puits gauche plus profond au début et un puits droit plus profond à la fin |
| $Y>0{,}35$ | Un seul minimum à $x$ élevé |

Le basculement des profondeurs se produit à $h-Ts=0$. À cette température, $g(x)$ est symétrique autour de $x=1/2$.

**d)** La fenêtre bistable est **approximativement $0{,}30<Y<0{,}35$**, jusqu'aux limites de métastabilité données par les replis de la figure. Les compositions basse et haute, identifiables par leur réponse magnétique, peuvent **coder les deux états d'une mémoire** à température choisie dans la fenêtre.

### Q53

**II.D..6**

#### Solution

La contribution d'interaction doit suffire à vaincre la convexité due à l'entropie près de $x=1/2$. La courbure est minimale en $1/2$ et vaut

$$g''(1/2)=4k_BT-2J$$

À la température où les deux états purs sont de même enthalpie libre, $Y_*=1/\ln A$. Deux minima symétriques apparaissent à cette température si la courbure centrale est négative. La condition s'écrit

$$\boxed{\varepsilon>\frac{4}{\ln A}}$$

Pour $A=20$, le seuil correspondant vaut environ **$1{,}34$**. La valeur $1{,}7$ est suffisante et un double puits subsiste sur un intervalle de température autour de $Y_*$.

## Seconde partie — Chimie

## III — Bistabilité magnétique

## III.A — Le ligand bipyridine (bipy)

### Q54

**III.A..1**

#### Solution

La 2,2′-bipyridine comporte deux cycles de pyridine reliés par la liaison simple C2–C2′. En numérotant à partir de l'azote, un cycle s'écrit `N1=C2-C3(H)=C4(H)-C5(H)=C6(H)-N1`. Le second porte les mêmes attaches avec les indices primés. Les positions 3, 4, 5 et 6 de chaque cycle portent chacune un H. La formule est **$\mathrm{C_{10}H_8N_2}$**.

### Q55

**III.A..2**

#### Solution

La bipy est **bidentate** par les deux doublets des azotes pyridiniques et forme un cycle chélate avec le métal. Lors d'un échange, une seule molécule de bipy remplace deux pyridines monodentates. La libération de deux molécules pour une seule fixée contribue à l'effet chélate.

## III.B — Synthèse de ligands pour des composés à transition de spin

### Q56

**III.B..1**

#### Solution

Pour décrire les structures de la figure 7, on note $B$ le fragment divalent `-CH2-CH2-O-CH2-CH2-O-CH2-CH2-`. Le diol de départ est donc `HO-B-OH`. Sur chacun des cycles issus de **4**, C1 porte le groupe formyle, et C2 et C3 sont les carbones porteurs des oxygènes phénoliques.

**a) Synthèse de 3**

1. **3 est le ditosylate `TsO-B-OTs`**. Pour chaque extrémité, un doublet de l'oxygène alcoolique attaque le soufre électrophile de TsCl. Le chlorure part et la triéthylamine enlève le proton sur l'oxygène, ce qui forme l'ester sulfonique.
2. La triéthylamine est **une base qui capte l'acide libéré** sous la forme $\mathrm{Et_3NH^+Cl^-}$.
3. Les deux groupes OH sont ainsi convertis en **groupes partants tosylate**, adaptés aux substitutions sur les carbones primaires du pont.

**b) Étude de la réactivité de 4**

1. **4 est le 2,3-dihydroxybenzaldéhyde.**
2. Un tautomère cétonique est `C1(H)(CHO)-C2(=O)-C3(OH)=C4(H)-C5(H)=C6(H)-C1`, avec fermeture sur le même C1. Il résulte du transfert du H de O2 sur C1 et du déplacement de la liaison double vers O2.
3. Cette forme est très minoritaire, car la forme phénolique bénéficie de **l'aromaticité du cycle**.
4. Le **pentane-2,4-dione**, $\mathrm{CH_3COCH_2COCH_3}$, fournit un exemple. Son énol $\mathrm{CH_3COCH=C(OH)CH_3}$ prédomine notamment en milieu peu polaire, par conjugaison et liaison hydrogène intramoléculaire.
5. Le phénolate est stabilisé par délocalisation de la charge sur le système $\pi$ aromatique. Dans le cyclohexanolate, la charge reste localisée sur O. Cela rend la déprotonation du phénol plus favorable et son $pK_a$ plus faible.
6. **Le proton de l'OH en C2, ortho au formyle, est le plus acide** dans le raisonnement mésomère. Son phénolate possède une forme limite portant la charge sur l'oxygène du carbonyle. Cette délocalisation vers le formyle manque pour l'OH méta en C3.

**c) Synthèse de 5**

**1.** Le bilan de la monodéprotonation est

$$\boxed{\mathbf{4}+\mathrm{NaH}\longrightarrow\mathbf{5}+\mathrm{H_2}}$$

**5 est le phénolate de sodium en C2**, avec l'OH de C3 intact.

**2–3.** Dans la séquence expérimentale, l'hydrure arrache un H à un méthyle du DMSO et libère $\mathrm H_2$. **A est le sel de sodium de l'anion dimsyle** $\mathrm{[CH_3-S(=O)-CH_2]^-}$, chargé sur le carbone déprotoné dans la représentation principale.

**4.** Le carbone basique de A capte le proton de l'OH en C2. Le doublet de la liaison O–H reste sur O2, donnant **5** et régénérant le DMSO.

**d) Synthèse de 6.** Le phénolate de **5** attaque le carbone primaire porteur du brome dans $\mathrm{CH_2{=}CH{-}CH_2Br}$ suivant un mécanisme **$\mathrm{S_N2}$**, avec départ de $\mathrm{Br^-}$. **6 est le 2-(prop-2-én-1-yloxy)-3-hydroxybenzaldéhyde**, avec l'éther allylique en C2 et l'OH libre en C3.

**e) Synthèse de 7.** Le carbonate forme le phénolate à partir de l'OH libre en C3 de **6**. Deux substitutions $\mathrm{S_N2}$ aux extrémités de **3** donnent le pont `C3-O-B-O-C3'`, les deux C2 restant protégés. Le bilan formel, avec neutralisation des deux protons par le carbonate, est

$$\boxed{\mathbf{3}+2\,\mathbf{6}+\mathrm{K_2CO_3}\longrightarrow\mathbf{7}+2\,\mathrm{KOTs}+\mathrm{CO_2}+\mathrm{H_2O}}$$

**f) Synthèse de 8.** Le palladium sur carbone **catalyse la désallylation des deux éthers en C2 et C2′**. **8** conserve le pont `C3-O-B-O-C3'` et les deux formyles en C1 et C1′, et récupère les deux OH en C2 et C2′.

**g) RMN de 8**

1. Le singulet à $10{,}81\ \mathrm{ppm}$ correspond aux **deux OH phénoliques**, déblindés par liaison hydrogène intramoléculaire avec les carbonyles ortho. L'échange H/D avec $\mathrm{D_2O}$ efface leur signal en RMN du proton.
2. Les attributions concordent avec la symétrie de **8**.

| Déplacement chimique (ppm) | Multiplicité, intégration | Attribution |
|---|---|---|
| 10,81 | s, 2 H | OH phénoliques |
| 9,94 | s, 2 H | CH des deux aldéhydes équivalents |
| 7,3–6,8 | m, 6 H | Trois H aromatiques sur chacun des deux cycles |
| 4,2 | t, 4 H | Deux $\mathrm{CH_2}$ terminaux immédiatement voisins de $\mathrm{ArO}$ |
| 3,9 | t, 4 H | Deux $\mathrm{CH_2}$ voisins des précédents, côté oxygènes internes |
| 3,77 | s, 4 H | Motif central $\mathrm{OCH_2CH_2O}$, équivalence par symétrie |

Les deux triplets correspondent au couplage avec les deux H du $\mathrm{CH_2}$ adjacent. Les quatre protons du motif central sont équivalents en déplacement chimique et leur couplage mutuel ne donne pas de dédoublement résolu.

**h) IR de 8**

1. **$3300\ \mathrm{cm^{-1}}$** correspond à l'élongation O–H phénolique et **$1650\ \mathrm{cm^{-1}}$** à l'élongation C=O des aldéhydes.
2. La conjugaison du carbonyle avec le cycle aromatique abaisse l'ordre de liaison effectif du C=O. La liaison hydrogène avec l'OH ortho l'affaiblit aussi. Il en résulte une fréquence d'élongation plus basse.

**i) Accès direct à 8**

1. Les deux équivalents de NaH permettent la formation du bis-phénolate de **4**. O3 d'un dianion attaque un carbone terminal de **3** en chassant le tosylate, puis O3 d'un second dianion substitue l'autre tosylate. La protonation finale des deux phénolates O2 rend les deux OH de **8**.
2. Les deux autres produits de double substitution intermoléculaire ont les ponts **`C2-O-B-O-C2'`** et **`C2-O-B-O-C3'`**. Après protonation, les OH libres sont respectivement en C3 et C3′ pour le premier, en C3 et C2′ pour le second. Les formyles subsistent.
3. Le passage **4** vers **6** bloque temporairement O2 par allylation, imposant la réaction de O3. Le passage **7** vers **8** libère O2 pour la suite de la synthèse et pour la coordination du fer.
4. Dans le bis-phénolate, la délocalisation vers le formyle diminue la nucléophilie de O2. Il est aussi plus encombré, entre le formyle et le substituant oxygéné de C3. Une association de $\mathrm{Na^+}$ à O2 et au carbonyle peut renforcer la préférence pour O3. **L'alkylation en C3 est donc favorisée**, même en voie directe.

**j) Synthèse du ligand macrocyclique 2**

**1.** Notons $L$ le macrocycle neutre **2**. La double condensation de **8** avec l'éthylènediamine crée deux imines. Le bilan avec le sel de baryum est

$$\boxed{\mathbf{8}+\mathrm{H_2NCH_2CH_2NH_2}+\mathrm{Ba(ClO_4)_2}\longrightarrow[\mathrm{Ba}(L)](\mathrm{ClO_4})_2+2\,\mathrm{H_2O}}$$

Dans **9**, le pont polyéther relie toujours C3 à C3′ et la chaîne `-CH=N-CH2-CH2-N=CH-` relie C1 à C1′, ce qui ferme le macrocycle. Le baryum est complexé.

**2.** Un doublet d'une amine attaque un carbone aldéhydique. Des transferts de protons transforment l'adduit en carbinolamine. La protonation de son OH, le départ d'eau et la déprotonation de l'iminium donnent la première imine. La seconde amine condense sur l'autre aldéhyde selon la même séquence et ferme le cycle.

**3.** Sans le baryum, après la première condensation, le second bout amine peut attaquer l'aldéhyde d'une autre molécule de **8**. Les deux réactifs étant bifonctionnels, **des oligomères ou polyimines**, éventuellement cycliques à plus grande taille, concurrencent la fermeture recherchée.

**4.i.** Dans **8**, les **oxygènes des éthers, des aldéhydes et des phénols** portent des doublets donneurs. Un oxygène phénolate serait encore plus donneur si déprotonation il y a.

**4.ii.** Le cation $\mathrm{Ba^{2+}}$ peut interagir avec plusieurs doublets oxygénés de **8**, en particulier ceux du trajet polyéther. La coordination rapproche et oriente les deux bras aldéhydiques. Après la première imination, cette préorganisation favorise la fermeture intramoléculaire du second bout. C'est **l'effet de matrice**, ou effet template.

**k) Obtention de 2.** Le sulfate de guanidinium apporte $\mathrm{SO_4^{2-}}$, qui piège le baryum sous forme d'un précipité blanc de **$\mathrm{BaSO_4}$**. Cette décomplexation libère le macrocycle **2**.

### Q57

**III.B..2**

#### Solution

**a)** Dans la figure 6, le fer est entouré de deux N iminiques et de deux O phénolate du macrocycle, ainsi que de deux pyridines opposées. Sa géométrie est **octaédrique, avec les pyridines en positions axiales trans**.

**b)** Le ligand macrocyclique perd ses deux protons phénoliques et porte alors la charge $-2$. Les pyridines sont neutres. Le cation complexe porte la charge $+1$, compensée par un perchlorate. Le fer est donc **au degré d'oxydation $+\mathrm{III}$**.

**c)** Deux équivalents de pyridine se fixent sur le fer. Deux autres peuvent **capter les deux protons** libérés lors de la formation des liaisons aux phénolates.

**d)** La bande est celle de l'élongation C=N des imines. La coordination de l'azote au fer modifie la répartition électronique et abaisse la constante de force effective du C=N, d'où le déplacement de **$1625$ à $1605\ \mathrm{cm^{-1}}$**.

**e)** Les **éthers-couronnes** permettent l'extraction sélective d'ions métalliques selon l'adéquation entre leur rayon et la taille de la cavité.

## III.C — Étude de la transition de spin du complexe $\mathrm{Fe(bipy)_2(NCS)_2}$

### Q58

**III.C..1**

#### Solution

**a)** Les deux bipy sont neutres et les deux $\mathrm{NCS^-}$ apportent une charge totale de $-2$. Le complexe neutre contient donc **$\mathrm{Fe^{II}}$**.

**b)** Le complexe formé a une faible solubilité dans le méthanol, compatible avec sa neutralité, ses cycles aromatiques et sa stabilisation dans le solide. **Lorsque sa concentration atteint la saturation, il précipite.**

**c)** **Une oxydation par le dioxygène de l'air est à envisager**, en particulier en solution, car le centre est au degré $+\mathrm{II}$ et peut passer à $+\mathrm{III}$. La stabilité effective dépend du potentiel du couple sous cette coordination et de la cinétique, qui ne sont pas fournis.

### Q59

**III.C..2**

#### Solution

**a)** Les deux formes de Lewis principales, reliées par mésomérie, sont **$\mathrm{{}^{-}S{-}C{\equiv}N}$** et **$\mathrm{S{=}C{=}N^{-}}$**. Dans la première, S a trois doublets libres et N en a un. Dans la seconde, S et N en ont deux chacun.

**b)** Le carbone a deux directions de liaison, sans doublet libre. **N–C–S est linéaire** d'après le modèle VSEPR.

**c)** La coordination se fait par le doublet de N. Le carbone reste entouré de deux domaines électroniques et **le fragment N–C–S demeure sensiblement linéaire**. L'angle Fe–N–C est un angle distinct.

**d)** En **spectroscopie IR**, on cherche la bande intense associée à l'élongation C–N, vers $2{,}1\times 10^3\ \mathrm{cm^{-1}}$, que l'on compare à celle de l'ion libre. Les autres bandes du motif NCS peuvent confirmer l'attribution.

**e)** Les quatre N des deux bipy et les deux N des thiocyanates donnent une **première sphère octaédrique**.

**f)** On place Fe à l'origine et ses six donneurs aux sommets $\pm x$, $\pm y$, $\pm z$ d'un octaèdre. Une paire dans la dernière colonne représente une bipy.

| Isomère | Sommets occupés par les NCS | Paires de sommets occupées par les bipy |
|---|---|---|
| trans | $+z$ et $-z$ | $(+x,+y)$ et $(-x,-y)$ |
| cis, une forme | $+z$ et $+x$ | $(-x,+y)$ et $(-y,-z)$ |
| cis, forme miroir | $+z$ et $+x$ | $(-x,-y)$ et $(+y,-z)$ |

Le trans est achiral. Les deux cis sont **les énantiomères $\Delta$ et $\Lambda$**, images par réflexion par rapport au plan $xz$ dans cette représentation.

**g)** Un isomère géométrique peut être favorisé par l'équilibre de complexation ou avoir une solubilité plus faible et être seul à atteindre la saturation. **Le précipité sélectionne alors cet isomère.** Les données ne permettent pas de déduire l'identité de l'isomère par un critère de solubilité. Si le solide est cis, une précipitation en milieu achiral peut réunir les deux énantiomères.

### Q60

**III.C..3**

#### Solution

**a)** Le fer neutre a la configuration **$[\mathrm{Ar}]\,3d^6\,4s^2$** et le centre ferreux **$[\mathrm{Ar}]\,3d^6$**.

**b)** Les deux électrons retirés à l'ionisation proviennent de la sous-couche $4s$. Le nombre d'électrons $3d$ reste donc **6** dans le décompte ionique.

**c)** L'état $t_{2g}^6e_g^0$ a trois paires, l'état $t_{2g}^4e_g^2$ en a une d'après Hund. Leur écart d'énergie est $2(\Delta-D)$ comme en Q29.

**Pour $\Delta>D$, BS est $t_{2g}^6e_g^0$. Pour $\Delta<D$, HS est $t_{2g}^4e_g^2$.**

Au seuil $\Delta=D$, les deux énergies coïncident dans ce modèle. Le remplissage $t_{2g}^5e_g^1$, à deux paires, a l'énergie moyenne des deux et n'est jamais seul de plus basse énergie.

**d)** Les six électrons sont appariés en BS, tandis que quatre sont célibataires de spins parallèles en HS. Ainsi, **$S_{\mathrm{BS}}=0$ et $S_{\mathrm{HS}}=2$**.

## III.D — Systèmes à transition de spin dans le milieu biologique : hémoglobine et myoglobine

### Q61

**III.D..1**

#### Solution

**a)** Le circuit interne conjugué, sensiblement plan, passe par douze C, deux N iminiques et deux N pyrroliques. Les C et N iminiques apportent chacun un électron $\pi$, et chacun des deux N pyrroliques apporte un doublet. Le total de **18 électrons $\pi$** satisfait la règle de Hückel avec $n=4$. La porphyrine est aromatique.

**b)** La conjugaison étendue permet des transitions électroniques $\pi\to\pi^\star$ absorbant dans le visible, ce qui donne **une couleur intense**.

**c)** Après perte des deux H des N pyrroliques, la porphyrine sous forme dianionique **se coordonne par ses quatre N** équatoriaux autour de $\mathrm{Fe^{II}}$.

**d)** Le macrocycle préorganise quatre sites donneurs et stabilise la fixation par le cumul des **effets chélate et macrocyclique**. Le pyrrole neutre offre en outre un doublet engagé dans son aromaticité, donc peu disponible pour une coordination par N.

### Q62

**III.D..2**

#### Solution

**a)** La représentation de Lewis usuelle est **$\mathrm{O{=}O}$ avec deux doublets libres sur chaque O**.

**b)** Les électrons de cœur occupent les couches internes et participent peu aux liaisons. Les électrons de valence occupent les couches externes et interviennent dans les liaisons et réactions. Pour O, $1s^2$ est le cœur et $2s^22p^4$ la valence.

**c)** En prenant $z$ pour axe internucléaire, les orbitales de valence sont rangées ci-dessous du bas vers le haut en énergie. Les deux orbitales $\pi$ d'un même niveau sont dégénérées.

| Niveau moléculaire | Occupation |
|---|---|
| $\sigma_{2s}$ | ↑↓ |
| $\sigma_{2s}^{\star}$ | ↑↓ |
| $\sigma_{2p_z}$ | ↑↓ |
| $\pi_{2p_x}$ et $\pi_{2p_y}$ | ↑↓ dans chacune |
| $\pi_{2p_x}^{\star}$ et $\pi_{2p_y}^{\star}$ | ↑ dans chacune |
| $\sigma_{2p_z}^{\star}$ | vide |

Les deux électrons des $\pi_{2p}^{\star}$ suivent la règle de Hund. La configuration comporte en plus $(\sigma_{1s})^2(\sigma_{1s}^{\star})^2$ pour les électrons de cœur.

**d)** Les orbitales de cœur, liantes et antiliantes également occupées, ne contribuent pas à l'indice. Parmi les électrons de valence, il y en a huit liants et quatre antiliants.

$$\boxed{I_{\mathrm{O_2}}=\frac{8-4}{2}}$$

L'indice vaut **2**. Les deux électrons célibataires parallèles donnent **$S=1$**, donc un état fondamental triplet et paramagnétique.

### Q63

**III.D..3**

#### Solution

**a)** La réduction remplit progressivement les orbitales $\pi_{2p}^{\star}$ du dioxygène, l'occupation des niveaux inférieurs restant celle de Q62.

| Ion | Configuration électronique | Structure de Lewis |
|---|---|---|
| $\mathrm{O_2^{\bullet-}}$ | Trois électrons dans les deux $\pi_{2p}^{\star}$, avec une orbitale doublée et un électron célibataire | $\mathrm{{}^{\bullet}O{-}O^-}$ et sa forme miroir. Deux doublets sur O radicalaire et trois sur $\mathrm{O^-}$. |
| $\mathrm{O_2^{2-}}$ | Quatre électrons dans les deux $\pi_{2p}^{\star}$, tous appariés | $\mathrm{{}^{-}O{-}O^-}$, trois doublets sur chaque O. |
| $\mathrm{O^{2-}}$ | $1s^2\,2s^2\,2p^6$ | O de charge $-2$ avec quatre doublets libres. |

**b)** Chaque électron ajouté à une orbitale antiliante retire $1/2$ à l'indice. **L'indice est $3/2$ pour le superoxyde et 1 pour le peroxyde.**

**c)** Le superoxyde est un **radical**, susceptible de transferts monoélectroniques et de dismutation. Le peroxyde est à électrons appariés et sa liaison O–O d'indice 1 est susceptible de rupture, notamment dans des réactions d'oxydoréduction. L'oxyde est la forme monoatomique, à oxygène totalement réduit et **très fortement basique**. Dans l'eau, il capte un proton et forme deux ions hydroxyde. La comparaison dépend donc de la réaction considérée.

### Q64

**III.D..4**

#### Solution

**a)** Dans les deux schémas, Por désigne le dianion de porphyrine, qui présente quatre N au fer dans le plan équatorial. Dans les protéines, une histidine proximale complète la coordination d'un côté du plan.

```text
Désoxyhème                Oxyhème
                             O terminal
                            /
                          O lié au Fe
                          |
Fe(II) HS — Por           Fe(III) BS — Por
|                         |
N de His                  N de His
```

Dans le désoxyhème, Fe(II) est pentacoordonné dans la protéine et haut spin. Dans l'oxyhème, la coordination est complétée de l'autre côté par un O du dioxygène. Le motif Fe–O–O est coudé et Fe(III) est bas spin dans la description formelle du sujet.

**b)** La variation de degré d'oxydation du fer de II à III correspond au transfert formel d'un électron au ligand. L'espèce liée au fer est **le superoxyde $\mathrm{O_2^{\bullet-}}$**.

## IV — Contribution de l'entropie vibrationnelle à la transition de spin

### Q65

**IV...1**

#### Solution

On mesure l'absorption des photons infrarouges en fonction du nombre d'onde. Un photon est absorbé si son énergie correspond à un écart entre niveaux vibrationnels et si **la vibration fait varier le moment dipolaire** de la molécule.

### Q66

**IV...2**

#### Solution

Les élongations des liaisons covalentes usuelles ont des nombres d'onde de l'ordre de **$10^3\ \mathrm{cm^{-1}}$**. Pour les modes plus souples d'une sphère de coordination, l'ordre de grandeur peut être **$10^2\ \mathrm{cm^{-1}}$**.

### Q67

**IV...3**

#### Solution

**a)** À l'équilibre canonique, le facteur de Boltzmann est normalisé par $Z$.

$$\boxed{p_n=\frac{\exp[-\epsilon_n/(k_BT)]}{Z}}$$

**b)** La fréquence vérifie $\nu=c\widetilde\nu$. À $10^3\ \mathrm{cm^{-1}}$, avec $c\simeq3{,}0\times10^{10}\ \mathrm{cm\,s^{-1}}$, on trouve **$\nu\simeq3\times10^{13}\ \mathrm{Hz}$**. Un mode à $10^2\ \mathrm{cm^{-1}}$ correspond à environ $3\times10^{12}\ \mathrm{Hz}$.

**c)** On note $h_{\mathrm P}$ la constante de Planck et $u=h_{\mathrm P}\nu/(k_BT)$. Le facteur du niveau fondamental est $e^{-u/2}$ et les termes suivants forment une série géométrique de raison $e^{-u}$.

$$\boxed{Z=\frac{e^{-u/2}}{1-e^{-u}}}$$

**d)** Pour $u\ll1$, le numérateur tend vers 1 et le dénominateur est équivalent à $u$.

$$\boxed{Z\simeq\frac{k_BT}{h_{\mathrm P}\nu}}$$

**e)** En HS, le peuplement des orbitales $e_g$ antiliantes allonge et assouplit les liaisons métal–ligand. La fréquence du mode de respiration est plus basse, ce qui donne **$Z_{\mathrm{HS}}>Z_{\mathrm{BS}}$** à la même température.

**f)** Pour un abaissement de fréquence de 10 % de BS à HS, $\nu_{\mathrm{HS}}=0{,}90\,\nu_{\mathrm{BS}}$. Dans le modèle et la limite de Q67.d,

$$\Delta S_{\mathrm{vib}}\simeq R\ln\frac{\nu_{\mathrm{BS}}}{\nu_{\mathrm{HS}}}$$

Ainsi, avec $R\ln(1/0{,}90)$,

$$\boxed{\Delta S_{\mathrm{vib}}\simeq0{,}88\ \mathrm{J\,mol^{-1}\,K^{-1}}}$$

Une augmentation de 10 % donnerait $-R\ln(1{,}10)$, soit environ $-0{,}79\ \mathrm{J\,mol^{-1}\,K^{-1}}$.

**g)** À la température de transition, $\Delta G=0$. Si l'on retient uniquement la contribution entropique du mode étudié,

$$\Delta H\simeq T\,\Delta S_{\mathrm{vib}}$$

À $T=298{,}15\ \mathrm K$, pour l'abaissement de 10 %,

$$\boxed{\Delta H\simeq0{,}26\ \mathrm{kJ\,mol^{-1}}}$$

## Bilan

Le cerceau présente une bifurcation au moment où la courbure du potentiel effectif s'annule. Dans le modèle de spin idéal, l'enthalpie libre reste convexe et la population évolue continûment. Les interactions entre complexes peuvent créer deux puits et une hystérésis. En chimie, l'occupation des orbitales $e_g$ relie l'état de spin à la longueur des liaisons, à leurs fréquences de vibration et à la contribution de l'entropie à la conversion.
