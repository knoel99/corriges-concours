# X-ENS MP — Physique 2011 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

Comment un champ très faible peut-il faire basculer l’aimantation de protons plongés dans un champ intense ? Cette épreuve de quatre heures sur l’**imagerie par résonance magnétique** étudie la bobine qui produit le champ statique (I), l’écrantage dans un supraconducteur (II), l’aimantation à l’équilibre et la précession (III), puis l’excitation et la mesure par écho de spin (IV).

Les 36 questions suivent l’ordre du sujet. Chaque solution porte aussi son repère d’origine. Les applications numériques sont données à un chiffre significatif, comme demandé pour cette épreuve sans calculatrice.

## I. Production de champs magnétiques intenses et homogènes

### Q1
#### Solution

**I.1 — Courant.** Soit $s$ la réflexion par rapport à un plan méridien. L’antisymétrie s’écrit $\vec j(sM)=-s(\vec j(M))$. En un point de ce plan, le courant lui est donc normal. De plus, deux réflexions successives donnent une rotation quelconque autour de $Oz$, sous laquelle la distribution est invariante. Ainsi, pour $r>0$,

$$\boxed{\vec j(M)=j_\theta(r,z)\,\vec e_\theta}.$$

Les composantes radiale et axiale sont nulles. Sur l’axe, le courant doit être nul puisqu’il est normal à tous les plans méridiens. Réciproquement, une telle distribution vérifie l’antisymétrie demandée, car la réflexion inverse l’orientation azimutale.

### Q2
#### Solution

**I.2 — Champ.** Le champ magnétique est un vecteur axial. Le changement de signe associé à la réflexion compense celui de l’antisymétrie des courants. On a donc $\vec B(sM)=s(\vec B(M))$. Le champ appartient au plan méridien du point considéré et ses composantes sont indépendantes de $\theta$ par invariance de révolution.

$$\boxed{\vec B(M)=B_r(r,z)\,\vec e_r+B_z(r,z)\,\vec e_z}.$$

Sur l’axe, le champ est parallèle à $Oz$.

### Q3
#### Solution

**I.3 — Solénoïde long.** Loin des extrémités, on néglige les variations en $z$. Le flux à travers un cylindre coaxial est nul et les flux des bases se compensent, donc $B_r=0$. La projection azimutale de l’équation de Maxwell-Ampère donne

$$-\frac{\mathrm d B_z}{\mathrm dr}=\mu_0 j_\theta(r).$$

Le champ est constant dans chaque région sans courant. À l’extérieur, cette constante est nulle puisque le champ créé par la bobine tend vers zéro à grande distance radiale. En intégrant de $r$ à $R_2$ dans le bobinage, on trouve $B_z(r)=\mu_0j_\theta(R_2-r)$. Dans tout l’alésage $r<R_1$, le champ est **axial et uniforme**, de valeur algébrique au centre

$$\boxed{B_0=\mu_0j_\theta(R_2-R_1)}.$$

### Q4
#### Solution

**I.4 — Effet Joule.** La puissance volumique vaut $\vec j\cdot\vec E=j_\theta^2/\sigma$. Elle est constante dans le volume conducteur $V=\pi L(R_2^2-R_1^2)$. Ainsi

$$P_J=\frac{\pi L}{\sigma}(R_2^2-R_1^2)j_\theta^2.$$

En éliminant $j_\theta$ à l’aide de I.3, on obtient

$$\boxed{P_J=\frac{\pi L B_0^2}{\sigma\mu_0^2}\,\frac{R_2+R_1}{R_2-R_1}}.$$

### Q5
#### Solution

**I.5 — Rayon intérieur.** À $R_2$ fixé, le facteur géométrique a pour dérivée

$$\frac{\partial}{\partial R_1}\left(\frac{R_2+R_1}{R_2-R_1}\right)=\frac{2R_2}{(R_2-R_1)^2}.$$

Elle est strictement positive. Il faut **choisir le plus petit rayon intérieur compatible avec le passage de l’échantillon**. Pour un cylindre creux, la borne inférieure correspond à la limite $R_1\to0$.

### Q6
#### Solution

**I.6 — Ordre de grandeur des pertes.** Le facteur géométrique est au moins égal à l’unité, d’où

$$P_J\geqslant P_{\mathrm{inf}}.$$

$$P_{\mathrm{inf}}=\frac{\pi L}{\sigma}\left(\frac{B_0}{\mu_0}\right)^2.$$

Avec le cuivre et le champ de $1{,}3\,\mathrm T$, le rapport $B_0/\mu_0$ vaut $10^6\,\mathrm{A\,m^{-1}}$. Pour une longueur de $1\,\mathrm m$,

$$\boxed{P_{\mathrm{inf}}\simeq 5\times10^4\,\mathrm W}.$$

C’est la puissance d’environ **cinquante radiateurs de 1 kW**, avant même de ménager un alésage utile.

### Q7
#### Solution

**I.7 — Échauffement.** À champ et rayon intérieur fixés, la puissance dissipée par unité de volume est

$$\frac{P_J}{V}=\frac{B_0^2}{\sigma\mu_0^2(R_2-R_1)^2}.$$

Pour une capacité thermique volumique $c_V$, en négligeant les pertes thermiques pendant une durée $\Delta t$ et en gardant les propriétés du cuivre constantes,

$$\Delta T\simeq\frac{P_J\,\Delta t}{Vc_V}.$$

Il faut donc **choisir le plus grand rayon extérieur possible** à $R_1$ fixé. Doubler l’épaisseur du bobinage divise l’échauffement initial par quatre. Le coût et la masse de cuivre augmentent et l’approximation du solénoïde long exige $R_2\ll L$. Même en augmentant le volume, la puissance totale reste au-dessus de la borne de I.6. La température en régime permanent dépend du refroidissement.

### Q8
#### Solution

**I.8 — Réalisation du bobinage.** Le fil décrit une hélice de pas non nul. Le courant a une composante axiale, et la position des fils à $z$ fixé dépend de l’azimut. Les raccordements rompent aussi la symétrie.

On utilise **beaucoup de spires fines et jointives**, de pas très petit devant leur circonférence. On bobine les couches successives en aller-retour, en conservant le même sens de circulation autour de l’axe. Les courants axiaux se compensent alors en moyenne et les contributions azimutales s’ajoutent. On rapproche les fils d’alimentation et de retour.

### Q9
#### Solution

**I.9 — Effets de bord.** On place l’origine au milieu du solénoïde et on prend $B_0>0$. À chaque rayon, le champ axial d’une spire décroît avec la distance à son plan. Au centre d’un empilement uniforme, les spires proches contribuent des deux côtés. En allant vers un bout, on perd une partie de ces contributions au profit de spires plus éloignées. Le profil axial est **pair, maximal au centre, puis décroissant vers zéro de chaque côté**.

```text
    Bobinage uniforme             Bobinage compensé
 Bz ↑                          Bz ↑
    │        ╭───╮                │      ╭───────╮
    │      ╭─╯   ╰─╮              │     ╭╯       ╰╮
    │   ╭──╯       ╰──╮           │  ╭──╯         ╰──╮
    │───╯             ╰───        │──╯               ╰──
    └─────────0──────────→ z      └─────────0──────────→ z
    spires ▒▒▒▒▒▒▒▒               spires █▓▒▒▒▒▓█
```

On **renforce symétriquement les spires vers les deux bouts**, à distance suffisante du centre, ou on allège le bobinage central. La pente en zéro est déjà nulle par parité. On règle les enroulements de correction pour annuler aussi la courbure en zéro.

### Q10
#### Solution

**I.10 — Champ au voisinage de l’axe.** Posons $b(z)=B_z(0,z)$. Dans l’alésage, sans courant, la divergence et le rotationnel du champ sont nuls. Compte tenu de I.2,

$$\partial_r(r B_r)=-r\,\partial_z B_z,$$

$$\partial_r B_z=\partial_z B_r.$$

Le champ est régulier sur l’axe. En traversant l’axe selon un diamètre, la composante axiale est paire et la composante portée par le diamètre est impaire. Écrivons donc

$$B_r(r,z)=a(z)r+O(r^3),$$

$$B_z(r,z)=b(z)+c(z)r^2+O(r^4).$$

L’identification des termes en $r$ dans la première équation donne $2a=-b'$. Dans la seconde, elle donne $2c=a'$. Par suite,

$$\boxed{B_r(r,z)=-\frac r2 b'(z)+O(r^3)},$$

$$\boxed{B_z(r,z)=b(z)-\frac{r^2}{4}b''(z)+O(r^4)}.$$

Sur un segment intérieur à l’intervalle étudié, les dérivées sont bornées. L’écart transversal tend donc uniformément vers zéro avec $r$, et la correction axiale est d’ordre $r^2$. Le champ reste **quasiment uniforme dans un tube suffisamment étroit** autour du segment. Si le profil axial est constant, les deux premiers termes correctifs s’annulent.

## II. Utilisation de supraconducteurs

### Q11
#### Solution

**II.1 — Électron libre.** Dans le modèle proposé, la seule force est la force électrique. Pour un électron initialement au repos,

$$\boxed{m_e\frac{\mathrm d\vec v}{\mathrm dt}=-e\vec E}.$$

Le champ étant constant, l’intégration donne

$$\vec v(t)=-\frac{et}{m_e}\vec E.$$

### Q12
#### Solution

**II.2 — Courant.** La densité volumique de charge mobile est $-ne$. En dérivant $\vec j=-ne\vec v$ à densité constante, on trouve

$$\boxed{\frac{\partial\vec j}{\partial t}=\frac{ne^2}{m_e}\vec E}.$$

Un courant déjà établi persiste lorsque le champ électrique s’annule.

### Q13
#### Solution

**II.3 — Évolution du champ.** Dans l’approximation des régimes quasi-stationnaires magnétiques, on néglige le courant de déplacement. Les équations de Maxwell-Ampère et de Maxwell-Faraday s’écrivent

$$\vec\nabla\times\vec B=\mu_0\vec j,$$

$$\vec\nabla\times\vec E=-\partial_t\vec B.$$

Prenons le rotationnel de la première, puis dérivons par rapport au temps. En appliquant localement II.2 avec $n$ uniforme, il vient

$$\partial_t\bigl(\vec\nabla\times(\vec\nabla\times\vec B)\bigr)=\frac{\mu_0ne^2}{m_e}\,\vec\nabla\times\vec E.$$

La seconde équation donne finalement

$$\boxed{\partial_t\left(\vec\nabla\times(\vec\nabla\times\vec B)+\frac{\vec B}{\lambda^2}\right)=\vec 0},$$

$$\boxed{\lambda=\sqrt{\frac{m_e}{\mu_0ne^2}}}.$$

La quantité entre parenthèses est indépendante du temps. Sa valeur peut dépendre du point.

### Q14
#### Solution

**II.4 — Longueur caractéristique.** Pour $n=10^{28}\,\mathrm{m^{-3}}$, l’expression précédente donne, en unités SI,

$$\lambda=\sqrt{\frac{9{,}1\times10^{-31}}{1{,}3\times10^{-6}\times10^{28}\times(1{,}6\times10^{-19})^2}}\ \mathrm m.$$

$$\boxed{\lambda\simeq 5\times10^{-8}\,\mathrm m}.$$

La longueur de pénétration est de l’ordre de 50 nm.

### Q15
#### Solution

**II.5 — Effet Meissner.** L’équation (2) impose que la quantité indépendante du temps de II.3 soit nulle. Comme $\vec\nabla\cdot\vec B=0$, l’identité du formulaire ramène le double rotationnel à $-\Delta\vec B$. Dans le demi-espace $x>0$,

$$\frac{\mathrm d^2\vec B}{\mathrm dx^2}=\frac{\vec B}{\lambda^2}.$$

La solution générale est la somme d’un terme en $e^{x/\lambda}$ et d’un terme en $e^{-x/\lambda}$. La condition de champ borné à l’infini élimine le premier. Les courants étant répartis en volume, sans nappe singulière en $x=0$, le champ y est continu. La valeur extérieure fixe donc

$$\boxed{\vec B(x)=B_0 e^{-x/\lambda}\vec e_z}.$$

Le champ ne pénètre de façon appréciable que sur quelques longueurs $\lambda$. À l’échelle d’un échantillon macroscopique, **le cœur du supraconducteur est pratiquement dépourvu de champ**, ce qui rend compte de l’effet Meissner.

### Q16
#### Solution

**II.6 — Courant d’écrantage.** Pour un champ suivant $Oz$ ne dépendant que de $x$, l’équation de Maxwell-Ampère donne

$$\mu_0\vec j=-\frac{\mathrm d B_z}{\mathrm dx}\vec e_y.$$

On obtient donc

$$\boxed{\vec j(x)=\frac{B_0}{\mu_0\lambda}e^{-x/\lambda}\vec e_y}.$$

Ce courant parallèle à la surface se concentre sur la même épaisseur que le champ.

## III. Moments magnétiques et aimantation

### Q17
#### Solution

**III.1 — Énergie d’interaction.** En choisissant l’énergie nulle lorsque le dipôle est perpendiculaire au champ, on a

$$\boxed{U=-\vec\mu\cdot\vec B_0}.$$

Le minimum $U_{\min}=-\mu B_0$ correspond au moment parallèle au champ, de même sens. Le maximum $U_{\max}=+\mu B_0$ correspond au sens opposé. Pour $B_0=1{,}5\,\mathrm T$,

$$\boxed{U_{\min}\simeq-2\times10^{-26}\,\mathrm J},$$

$$\boxed{U_{\max}\simeq+2\times10^{-26}\,\mathrm J}.$$

### Q18
#### Solution

**III.2 — Distribution des orientations.** Il s’agit de la **loi de Boltzmann**, rencontrée par exemple pour la répartition des molécules d’une atmosphère isotherme dans le champ de pesanteur. À angle solide élémentaire fixé, la probabilité est maximale lorsque l’énergie est minimale. La direction la plus probable est donc **celle de $+\vec e_z$**.

### Q19
#### Solution

**III.3 — Coordonnées sphériques.** Soient $\theta$ l’angle de $\vec\mu$ avec $+\vec e_z$ et $\varphi$ son azimut. La projection sur l’axe polaire donne

$$\boxed{U=-\mu B_0\cos\theta}.$$

L’angle solide est l’aire correspondante sur la sphère unité. Les côtés élémentaires ont pour longueurs $\mathrm d\theta$ et $\sin\theta\,\mathrm d\varphi$, d’où

$$\boxed{\mathrm d^2\Omega=\sin\theta\,\mathrm d\theta\,\mathrm d\varphi}.$$

La colatitude varie de $0$ à $\pi$ et l’azimut de $0$ à $2\pi$.

### Q20
#### Solution

**III.4 — Agitation thermique.** Pour toute orientation, $|U|/(k_BT)$ est majoré par

$$a=\frac{\mu B_0}{k_BT}.$$

À température ambiante, prise égale à $3\times10^2\,\mathrm K$, et pour le champ de III.1,

$$\boxed{a\simeq5\times10^{-6}}.$$

L’approximation $|U|\ll k_BT$ est donc **excellente pour toutes les directions**.

### Q21
#### Solution

**III.5 — Moyenne sur l’échantillon.** Dans le modèle de protons indépendants à l’équilibre, les moments ont tous la loi (3). La loi des grands nombres appliquée à chaque composante assure que la moyenne empirique $\vec M/N$ est proche de l’espérance d’un moment. Ainsi

$$\boxed{\vec M\simeq N\langle\vec\mu\rangle}.$$

Les écarts types des composantes de la somme sont au plus de l’ordre de $\mu\sqrt N$. Pour une bonne précision relative, ce terme doit être petit devant $N\|\langle\vec\mu\rangle\|$.

### Q22
#### Solution

**III.6 — Loi de Curie.** Avec le paramètre $a$ de III.4, le poids de Boltzmann se développe sous la forme

$$e^{a\cos\theta}=1+a\cos\theta+O(a^2).$$

L’intégrale du terme linéaire sur la sphère est nulle par symétrie entre hémisphères. Il vient $Z=4\pi+O(a^2)$ et, au premier ordre,

$$\boxed{\mathrm dp\simeq\frac{1+a\cos\theta}{4\pi}\,\mathrm d^2\Omega}.$$

La moyenne des composantes transversales est nulle par invariance en $\varphi$. La partie isotrope ne contribue pas non plus à la moyenne longitudinale. Il reste

$$\langle\mu_z\rangle\simeq\frac{\mu a}{2}\int_0^\pi\cos^2\theta\sin\theta\,\mathrm d\theta.$$

Le changement de variable $u=\cos\theta$ ramène le calcul à une intégrale élémentaire,

$$\int_{-1}^1 u^2\,\mathrm du=\frac{2}{3}.$$

Par conséquent,

$$\boxed{\langle\vec\mu\rangle\simeq\frac{\mu^2}{3k_BT}\vec B_0}.$$

Avec la définition de l’aimantation comme somme des moments, la loi de Curie s’écrit à cet ordre

$$\boxed{\vec M\simeq\frac{C}{T}\vec B_0},$$

$$\boxed{C=\frac{N\mu^2}{3k_B}}.$$

### Q23
#### Solution

**III.7 — Couple magnétique.** Le champ exerce sur le dipôle le couple

$$\boxed{\vec\Gamma=\vec\mu\wedge\vec B_0}.$$

Il est nul pour les deux orientations colinéaires au champ.

### Q24
#### Solution

**III.8 — Précession de Larmor.** Le théorème du moment cinétique impose $\mathrm d\vec S/\mathrm dt=\vec\Gamma$. Comme $\vec\mu=\gamma\vec S$ et $\gamma=2\mu/\hbar$, il vient

$$\frac{\mathrm d\vec\mu}{\mathrm dt}=\gamma\vec\mu\wedge\vec B_0.$$

En inversant l’ordre du produit vectoriel, on reconnaît l’équation d’une rotation uniforme,

$$\frac{\mathrm d\vec\mu}{\mathrm dt}=\vec\omega_0\wedge\vec\mu,$$

$$\vec\omega_0=-\gamma\vec B_0.$$

La norme et la projection de $\vec\mu$ sur $Oz$ sont constantes. Son extrémité décrit donc un cercle autour de l’axe, réduit à un point en cas d’alignement. La pulsation algébrique est

$$\boxed{\omega_0=-\gamma B_0}.$$

Pour $B_0=1{,}5\,\mathrm T$,

$$\boxed{\omega_0\simeq-4\times10^8\,\mathrm{rad\,s^{-1}}}.$$

### Q25
#### Solution

**III.9 — Mouvement cyclotron.** Pour un proton de charge $+e$, la force de Lorentz donne

$$\frac{\mathrm d\vec v}{\mathrm dt}=\left(-\frac{e}{m_p}\vec B_0\right)\wedge\vec v.$$

La vitesse, initialement perpendiculaire au champ, reste dans le plan transverse et garde sa norme. La trajectoire est circulaire, de pulsation algébrique

$$\boxed{\omega_c=-\frac{eB_0}{m_p}}.$$

Au même champ, $\omega_c\simeq-10^8\,\mathrm{rad\,s^{-1}}$. En effectuant le rapport avant arrondi,

$$\frac{\omega_0}{\omega_c}=\frac{2\mu m_p}{e\hbar},$$

$$\boxed{\frac{\omega_0}{\omega_c}\simeq 3}.$$

Les deux rotations ont **le même sens**. La précession du moment intrinsèque est environ trois fois plus rapide que la rotation orbitale.

## IV. Résonance magnétique

### Q26
#### Solution

**IV.1 — Équation collective.** Chaque moment obéit à l’équation de III.8 dans le champ total. Comme le champ et le rapport gyromagnétique sont communs à tous les protons, on peut sommer ces équations et factoriser le produit vectoriel.

$$\boxed{\frac{\mathrm d\vec M}{\mathrm dt}=(\vec\omega_0+\vec\omega_1(t))\wedge\vec M},$$

$$\boxed{\vec\omega_1(t)=-\gamma\vec B_1(t)}.$$

Le produit scalaire de la dérivée avec $\vec M$ est nul. La norme de l’aimantation est donc constante dans ce modèle.

### Q27
#### Solution

**IV.2 — Repère tournant.** Les dérivées dans les repères $R$ et $R'$ vérifient

$$\left(\frac{\mathrm d\vec M}{\mathrm dt}\right)_R=\left(\frac{\mathrm d\vec M}{\mathrm dt}\right)_{R'}+\omega\vec u_Z\wedge\vec M.$$

Notons $\omega_1=\gamma B_1$ la norme de la vitesse angulaire due au champ auxiliaire et $\delta\omega=\omega-\omega_0$ le désaccord. Dans $R'$, le champ auxiliaire est porté par $\vec u_X$. L’équation devient

$$\boxed{\left(\frac{\mathrm d\vec M}{\mathrm dt}\right)_{R'}=\vec\Omega\wedge\vec M},$$

$$\boxed{\vec\Omega=-\omega_1\vec u_X-\delta\omega\,\vec u_Z}.$$

Le vecteur de rotation est constant dans ce repère tant que l’amplitude et la pulsation du champ tournant sont fixes.

### Q28
#### Solution

**IV.3 — Sélectivité de la résonance.** Initialement, $\vec M_0=M_0\vec u_Z$ avec $M_0=CB_0/T$. La projection de $\vec M$ sur $\vec\Omega$ reste constante. Dans $R'$, son extrémité décrit donc un cercle de rayon

$$\rho=\frac{\|\vec\Omega\wedge\vec M_0\|}{\|\vec\Omega\|}.$$

La distance au point de départ ne dépasse pas le diamètre. Comme le point de départ appartient à $Oz$, la norme $M_\perp$ de la composante transversale est elle aussi majorée par ce diamètre. Ainsi, à tout instant,

$$\boxed{\frac{M_\perp}{M_0}\leqslant\frac{2\omega_1}{\sqrt{\omega_1^2+(\delta\omega)^2}}}.$$

Pour $|\delta\omega|\gg\omega_1$, les deux composantes transversales restent petites. Une bascule importante exige un désaccord de l’ordre de $\omega_1$ ou inférieur. C’est une plage très étroite puisque le rapport $\omega_1/|\omega_0|$ vaut $B_1/B_0$, très petit devant l’unité.

### Q29
#### Solution

**IV.4 — Bascule à la résonance.** Pour $\omega=\omega_0$, la rotation dans $R'$ s’effectue autour de $-\vec u_X$. Initialement, la dérivée pointe vers $+\vec u_Y$. On en déduit

$$\boxed{\vec M(t)=M_0\bigl(\sin(\omega_1t)\,\vec u_Y(t)+\cos(\omega_1t)\,\vec u_Z\bigr)}.$$

Dans $R$, le vecteur $\vec u_Y(t)$ tourne lui-même autour de $Oz$. On a $\vec u_Y(t)=-\sin(\omega_0t)\vec e_x+\cos(\omega_0t)\vec e_y$. À gauche, les flèches indiquent le sens de parcours de la pointe de $\vec M$. À droite, chaque boucle représente un tour rapide autour de $Oz$ pendant la descente de la pointe.

```text
      Dans R′, vue depuis +X              Dans R, vue de côté
              +Z                                  +z
               ● départ                            ● départ
           ↗       ↘                            (──┼──)      ↓
         ╱           ╲                        (────┼────)    ↓
    −Y  ●      O      ●  +Y                  (─────O─────)   équateur
         ╲           ╱                        (────┼────)    ↓
           ↖       ↙                            (──┼──)      ↓
               ●                                   ●
              −Z                                  −z
```

Dans $R'$, la pointe parcourt un grand cercle du plan $YZ$. Dans $R$, elle s’enroule rapidement sur la sphère de rayon $M_0$ en allant du pôle nord au pôle sud, puis remonte. La rotation azimutale est horaire vue depuis $+z$ puisque $\omega_0<0$.

### Q30
#### Solution

**IV.5 — Domaine de fréquences.** La fréquence est positive, quel que soit le sens de rotation.

$$f=\frac{|\omega_0|}{2\pi}.$$

En prenant la valeur de III.8,

$$\boxed{f\simeq 6\times10^7\,\mathrm{Hz}}.$$

Il s’agit de **radiofréquences**, dans la bande des ondes métriques (VHF).

### Q31
#### Solution

**IV.6 — Flux d’énergie.** Pour une onde plane progressive dans le vide, $\vec E$ et $\vec B_1$ sont orthogonaux et $E=cB_1$. La norme du vecteur de Poynting $\vec\Pi=\vec E\wedge\vec B_1/\mu_0$ vaut donc

$$\boxed{\|\vec\Pi\|=\frac{cB_1^2}{\mu_0}}.$$

Pour $B_1=3\times10^{-5}\,\mathrm T$,

$$\boxed{\|\vec\Pi\|\simeq2\times10^5\,\mathrm{W\,m^{-2}}}.$$

Cette norme est constante, puisque le champ magnétique tourne à module constant.

### Q32
#### Solution

**IV.7 — Impulsion de bascule.** Le premier quart de tour est réalisé lorsque $\omega_1\tau=\pi/2$. Avec le même champ auxiliaire qu’en IV.6,

$$\boxed{\tau=\frac{\pi}{2\gamma B_1}},$$

$$\boxed{\tau\simeq2\times10^{-4}\,\mathrm s}.$$

À cet instant, IV.4 donne $\vec M(\tau)=M_0\vec u_Y(\tau)$. Après coupure, les deux termes de $\vec\Omega$ s’annulent à la résonance. L’aimantation est donc **constante dans $R'$ et orientée vers $+Y$**. Dans $R$, pour $t>\tau$, elle s’écrit

$$\boxed{\vec M(t)=M_0\vec u_Y(t)}.$$

### Q33
#### Solution

**IV.8 — Déphasage.** Le désaccord local est petit devant $\omega_1$. À la fin de l’impulsion, les aimantations locales sont donc presque toutes orientées vers $+Y$. Une fois le champ auxiliaire coupé, chacune tourne dans $R'$ à la vitesse algébrique $-\delta\omega$ autour de $Z$. Pour un groupe de moments de même désaccord, la phase acquise depuis la coupure vaut

$$\phi(t)=-\delta\omega\,(t-\tau).$$

Au bout d’un temps de l’ordre de l’inverse de la dispersion des pulsations, les phases diffèrent sensiblement. Les composantes transversales se compensent alors partiellement. Pour une distribution continue usuelle des désaccords, **le signal transverse global s’atténue jusqu’à devenir très faible**, alors que chaque groupe conserve sa norme. La composante longitudinale reste voisine de zéro en l’absence de relaxation.

### Q34
#### Solution

**IV.9 — Écho de spin.** La seconde impulsion dure $2\tau$. À la résonance exacte, elle fait tourner l’aimantation de $\pi$ autour de $X$, ce qui change $+Y$ en $-Y$. Il n’y a aucune rotation libre dans $R'$ à la résonance. Ainsi

$$\boxed{\vec M(2T_E)=-M_0\vec u_Y(2T_E)}.$$

Considérons maintenant un groupe de désaccord non nul mais constant. On néglige ce désaccord pendant les impulsions, en conservant intégralement son effet pendant les intervalles libres. Posons

$$p=\delta\omega\,(T_E-\tau),$$

$$q=\delta\omega\,(T_E-2\tau).$$

Notons $\vec m$ l’aimantation locale divisée par sa norme, exprimée dans $R'$. Après la première impulsion,

$$\vec m(\tau)=\vec u_Y.$$

La rotation libre d’angle $-p$ autour de $Z$ donne

$$\vec m(T_E)=\sin p\,\vec u_X+\cos p\,\vec u_Y.$$

Le demi-tour autour de $X$ conserve la composante $X$ et inverse $Y$,

$$\vec m(T_E+2\tau)=\sin p\,\vec u_X-\cos p\,\vec u_Y.$$

La dernière rotation libre, d’angle $-q$, donne alors

$$\vec m(2T_E)=\sin(p-q)\,\vec u_X-\cos(p-q)\,\vec u_Y.$$

Les deux phases se compensent à une petite différence près,

$$p-q=\delta\omega\,\tau.$$

Cette phase est de l’ordre de $|\delta\omega|/\omega_1$, comme l’erreur due à l’inclinaison de l’axe pendant les impulsions. À l’ordre dominant, **tous les groupes se retrouvent vers $-Y$**, même si leurs phases à $T_E$ étaient très différentes.

$$\boxed{\vec M(2T_E)\simeq-M_0\vec u_Y(2T_E)}.$$

C’est l’écho de spin. La compensation des inhomogénéités statiques est exacte dans la limite des impulsions instantanées.

### Q35
#### Solution

**IV.10 — Relaxation.** Pour la matière grise, les temps de relaxation sont $T_1=0{,}9\,\mathrm s$ et $T_2=0{,}1\,\mathrm s$. Pendant la première impulsion, les corrections rapportées à $M_0$ sont au plus de l’ordre des rapports

$$\frac{\tau}{T_1}\simeq2\times10^{-4},$$

$$\frac{\tau}{T_2}\simeq2\times10^{-3}.$$

On peut donc négliger la relaxation pendant l’impulsion et partir de $(0,M_0,0)$ à $t=\tau$. Posons $s=t-\tau$ pour les instants postérieurs à la coupure. Les grandeurs $M_X$, $M_Y$ et $M_Z-M_0$ obéissent chacune à une équation de décroissance exponentielle. On obtient

$$\boxed{M_X(t)=0},$$

$$\boxed{M_Y(t)=M_0 e^{-s/T_2}},$$

$$\boxed{M_Z(t)=M_0\bigl(1-e^{-s/T_1}\bigr)}.$$

Voici les allures des courbes normalisées, avec l’origine des temps à la coupure.

```text
    MX / M₀              MY / M₀              MZ / M₀
 1 │                  1 ●                   1 ┊· · · · · · · · ·
   │                    │╲                    │          ╭──────
   │                    │ ╲                   │      ╭───╯
   │                    │  ╰╮                 │   ╭──╯
   │                    │   ╰───────          │ ╭─╯
 0 ●━━━━━━━━━━━━→ s   0 └────────────→ s    0 ●───────────────→ s
```

La décroissance de $M_Y$ est convexe, avec une valeur $M_0/e$ à $s=T_2$. La remontée de $M_Z$ est concave, avec une valeur $M_0(1-1/e)$ à $s=T_1$. Le retour longitudinal est neuf fois plus lent que la décroissance transversale.

### Q36
#### Solution

**IV.11 — Choix du délai.** L’écho corrige les déphasages statiques. La relaxation transversale agit pendant les deux intervalles libres. Pour des impulsions brèves, l’amplitude mesurée est donc

$$A(T_E)\simeq M_0 e^{-2T_E/T_2}.$$

Un écho trop précoce est peu sensible à $T_2$. Un écho trop tardif est trop faible. Pour un bruit absolu constant et $M_0$ connu, on maximise la sensibilité en posant $x=2T_E/T_2$.

$$\left|\frac{\partial A}{\partial T_2}\right|\simeq\frac{M_0}{T_2}\,x e^{-x}.$$

La dérivée de $x e^{-x}$ vaut $(1-x)e^{-x}$. Le maximum correspond à $x=1$. Pour la matière grise, avec $T_2=0{,}1\,\mathrm s$, on choisit donc

$$\boxed{T_E=\frac{T_2}{2}},$$

$$\boxed{T_E\simeq5\times10^{-2}\,\mathrm s}.$$

L’écho est ainsi observé vers $0{,}1\,\mathrm s$. Si l’amplitude initiale est inconnue, on relève plusieurs échos pour différents délais et on déduit $T_2$ de la pente $-1/T_2$ de $\ln(A/A_{\mathrm{ref}})$ en fonction de $2T_E$, avec une référence fixe.

## Bilan

Le solénoïde de cuivre dissiperait au moins **50 kW** pour le champ demandé en I.6. L’emploi d’un supraconducteur permet d’entretenir le courant sans cette dissipation. Dans l’échantillon, une très faible polarisation thermique suffit à produire une aimantation macroscopique. À la résonance, un champ tournant d’environ **30 µT** la fait basculer en **0,2 ms**. Le demi-tour suivant permet de séparer le déphasage réversible dû au champ statique de la décroissance transverse caractérisée par $T_2$.
