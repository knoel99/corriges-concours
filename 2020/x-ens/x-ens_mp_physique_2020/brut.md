# X-ENS MP — Physique 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |
| Révision | Claude Sonnet 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/1c8dd148a90b561c6dbd33f7e7865c8d8d7050ba#diff-a8289ccaf3eef75be561eb085a27b54c42b11654233b0f02a6a6260b7078b957) |

## Présentation du sujet

**Faisceaux gaussiens et pinces optiques.** Comment la lumière peut-elle retenir une bille alors qu’elle lui communique de la quantité de mouvement dans le sens de propagation ? Les parties I à III relient le profil transverse du champ à sa divergence. La partie IV calcule le moment dipolaire induit dans une sphère. La partie V confronte les deux forces optiques et évalue les fluctuations de la bille piégée.

L’épreuve comporte 37 questions en quatre heures, sans calculatrice. Les résultats numériques sont donnés à un chiffre significatif. On adopte la dépendance temporelle $e^{-i\omega t}$. Dans le vide, on note $k=\omega/c$ et $\lambda=2\pi/k$.

## I — Propagation et décomposition en ondes planes d’un champ électrique

### Q1

#### Solution

L’équation de Helmholtz s’écrit $(\partial_x^2+\partial_z^2+k^2)E=0$. Dans la représentation (3), la dérivée seconde en $x$ multiplie chaque exponentielle par $-\alpha^2$. La dérivée en $z$ porte sur le coefficient de Fourier. Il vient

$$
\int_{\mathbb R}\left[\partial_z^2\widetilde E(\alpha,z)+(k^2-\alpha^2)\widetilde E(\alpha,z)\right]e^{i\alpha x}\frac{\mathrm d\alpha}{2\pi}=0.
$$

Cette identité étant vraie pour tout $x$, la propriété (4) annule le coefficient de chaque exponentielle. En posant $\gamma^2=k^2-\alpha^2$, on obtient

$$
\boxed{\partial_z^2\widetilde E+\gamma^2\widetilde E=0.}
$$

### Q2

#### Solution

Si $|\alpha|<k$, on choisit la racine réelle positive $\gamma=\sqrt{k^2-\alpha^2}$. Les deux racines de l’équation caractéristique sont $\pm i\gamma$, d’où

$$
\boxed{\widetilde E(\alpha,z)=A_+(\alpha)e^{i\gamma z}+A_-(\alpha)e^{-i\gamma z}.}
$$

Si $|\alpha|>k$, on pose $\delta=\sqrt{\alpha^2-k^2}$ et $\gamma=i\delta$. Les deux solutions indépendantes donnent

$$
\boxed{\widetilde E(\alpha,z)=B_+(\alpha)e^{-\delta z}+B_-(\alpha)e^{\delta z}.}
$$

Au seuil $|\alpha|=k$, la dérivée seconde est nulle. **La solution est affine** en $z$, de la forme $C(\alpha)+zD(\alpha)$.

### Q3

#### Solution

Avec la branche retenue par l’énoncé, chaque terme a pour phase $\alpha x+\gamma z-\omega t$. C’est une onde plane progressive monochromatique polarisée selon $\vec e_y$, de vecteur d’onde

$$
\boxed{\vec k_\alpha=\alpha\vec e_x+\gamma\vec e_z.}
$$

Tous ces vecteurs ont la même norme $k$ et pointent vers les $z$ croissants. Le champ est leur superposition cohérente. **$A(\alpha)$ est la densité d’amplitude complexe** pour la mesure $\mathrm d\alpha/(2\pi)$. Son module pondère les directions et son argument fixe leur phase relative.

### Q4

#### Solution

Pour $\gamma=i\delta$, la contribution de l’intervalle $\mathrm d\alpha$ au champ complexe s’écrit

$$
\mathrm dE=A(\alpha)e^{-\delta z}e^{i(\alpha x-\omega t)}\frac{\mathrm d\alpha}{2\pi}.
$$

La phase se propage parallèlement au plan $z=0$, dans le sens de $\alpha\vec e_x$. L’amplitude décroît d’un facteur $e$ sur la distance $1/\delta$ selon $Oz$. C’est une **onde évanescente**, sans propagation de phase selon $z$.

### Q5

#### Solution

En $z=0$, le facteur de propagation vaut un. On a donc $\widetilde E(\alpha,0)=A(\alpha)$. La transformée directe de (3) donne

$$
\boxed{A(\alpha)=\int_{\mathbb R} E(x,0)e^{-i\alpha x}\,\mathrm dx.}
$$

## II — Étude de la limitation transversale d’un faisceau lumineux

### Q6

#### Solution

L’optique géométrique suppose que la longueur d’onde soit très petite devant les dimensions pertinentes, ici $\lambda\ll W_0$. Avec $\lambda=0{,}6\,\mu\mathrm m$ et une ouverture de quelques micromètres, $\lambda/W_0$ est de l’ordre de $10^{-1}$. Le critère n’est pas satisfait : **l’optique géométrique n’est pas applicable**. L’étalement angulaire est appréciable. **On observe la diffraction** perpendiculairement à la fente, que la propagation rectiligne seule ne décrit pas.

### Q7

#### Solution

Dans le modèle de la fente idéale, le champ en sortie vaut $E_0$ pour $|x|<W_0/2$ et s’annule ailleurs. D’après Q5,

$$
A(\alpha)=E_0\int_{-W_0/2}^{W_0/2}e^{-i\alpha x}\,\mathrm dx.
$$

En posant $u=\alpha W_0/2$, l’intégration donne

$$
\boxed{A(\alpha)=E_0W_0\,\frac{\sin u}{u}.}
$$

Par continuité, $A(0)=E_0W_0$. On choisit la phase de référence pour avoir $E_0$ réel positif.

L’amplitude s’annule pour $\alpha=2p\pi/W_0$ avec $p$ entier non nul. On la trace en fonction de $v=u/\pi$, soit $v=\alpha W_0/(2\pi)$, de sorte que les zéros tombent aux entiers. L’amplitude normalisée est paire. Le lobe central positif est entouré de lobes de signes alternés, entre les enveloppes $\pm 1/(\pi |v|)$.

```text
      A / (E0 W0)
    1                             *****
                                 ** | **
                                **  |  **
                               **   |   **
                              **    |    **
                              *     |     *
                             *      |      *
                            **      |      **
                           **       |       **
        ********           *        |        *           ********
    0 **-------***--------*---------+---------*--------***-------** -> v
                 ***    **          |          **    ***
                   ******           |           ******
                                    |
      -3       -2        -1         0         1         2         3
```

### Q8

#### Solution

La direction de propagation vérifie $\alpha=k\sin\theta$. L’argument du sinus cardinal est donc

$$
u=\frac{\pi W_0}{\lambda}\sin\theta.
$$

Le maximum global de l’amplitude normalisée se trouve en $\theta=0$, car $|\sin u|<|u|$ hors de l’origine. Les zéros correspondent à $u=p\pi$ pour $p$ entier non nul, soit

$$
\boxed{\sin\theta_p=p\,\frac{\lambda}{W_0}.}
$$

On conserve les directions physiquement accessibles, avec $|p|\lambda\leq W_0$. Les **deux premiers zéros** sont ainsi donnés par $|\sin\theta_1|=\lambda/W_0$. Dans l’approximation des petits angles demandée par l’énoncé ($\tan\theta\simeq\sin\theta\simeq\theta$), cela donne $|\theta_1|\simeq\lambda/W_0$.

Pour $u\ne 0$, le numérateur de la dérivée du sinus cardinal est $u\cos u-\sin u$. Les extrema secondaires correspondent aux racines non nulles de

$$
\boxed{\tan u=u.}
$$

Il y a une racine positive par intervalle $(p\pi,p\pi+\pi/2)$ pour $p$ entier strictement positif. Les racines négatives s’en déduisent par symétrie. On ne retient que celles pour lesquelles $|u|\leq\pi W_0/\lambda$.

### Q9

#### Solution

Les rayons parallèles à $Oz$ convergent au foyer image $F'$. Les rayons parallèles entre eux, inclinés de $\theta$, convergent au foyer secondaire repéré par le rayon non dévié passant par le centre optique. Son abscisse est $X=f'\tan\theta$, soit $X\simeq f'\theta$ dans les conditions de Gauss.

Le capteur enregistre une intensité proportionnelle au carré du module de l’amplitude. En utilisant Q7 et Q8 dans l’approximation des petits angles,

$$
\boxed{\frac{I_f(X)}{I_f(0)}\simeq\left[\frac{\sin(\pi W_0X/(\lambda f'))}{\pi W_0X/(\lambda f')}\right]^2.}
$$

Dans la coupe $y=0$, on observe **une tache centrale brillante**, encadrée de maxima secondaires décroissants séparés par des zéros d’intensité.

### Q10

#### Solution

Le premier zéro est à la distance $\Delta x\simeq f'|\theta_1|$ de $F'$. Ainsi

$$
\boxed{\Delta x\simeq\frac{f'\lambda}{W_0}.}
$$

La largeur totale est inversement proportionnelle à celle de l’ouverture. Plus la fente est fine, plus la tache est large. Pour les données de l’énoncé,

$$
2\Delta x\simeq 2\times 200\,\mathrm{mm}\times\frac{0{,}6\,\mu\mathrm m}{10\,\mu\mathrm m}.
$$

$$
\boxed{2\Delta x\simeq 2\,\mathrm{cm}.}
$$

## III — Source laser et faisceau gaussien

### Q11

#### Solution

La superposition des ondes progressant vers $z>0$ donne pour la partie propagative

$$
E_L(x,z)=\int_{-k}^{k} A(\alpha)\exp\!\left[i\alpha x+iz\sqrt{k^2-\alpha^2}\right]\frac{\mathrm d\alpha}{2\pi}.
$$

La transformée de la gaussienne du plan initial, donnée par (5), fournit

$$
\boxed{A(\alpha)=E_0 W_0\sqrt{\pi}\,\exp\!\left(-\frac{W_0^2\alpha^2}{4}\right).}
$$

Puisque $kW_0\gg1$, le spectre est négligeable au-delà de $|\alpha|=k$. Sur sa partie utile, $\gamma\simeq k-\alpha^2/(2k)$. Le prolongement des bornes admis dans l’énoncé donne alors

$$
\boxed{E_L(x,z)\simeq E_0W_0\sqrt{\pi}\,e^{ikz}\int_{\mathbb R}e^{-W_0^2\alpha^2/4}e^{i\alpha x-i\alpha^2z/(2k)}\frac{\mathrm d\alpha}{2\pi}.}
$$

### Q12

#### Solution

La loi $W(z)=W_0\sqrt{1+(z/z_R)^2}$ de (18) se développe près du col. Pour $z\ll z_R$, il vient

$$
W(z)\simeq W_0\left(1+\frac{z^2}{2z_R^2}\right).
$$

Pour $z\gg z_R$, la courbe tend vers une droite passant par l’origine,

$$
W(z)\sim W_0\frac{z}{z_R}.
$$

Le profil est croissant et convexe pour $z>0$, à tangente horizontale au col. Il passe par le point de coordonnées réduites $(1,\sqrt 2)$.

```text
      W / W0
      |                                         *
    3 |                                     ****
      |                                 ****
      |                              ***
      |                          ****
    2 |                      ****
      |                 *****
      |             ****
      |       ******
    1 ********
      |
      |
      |
    0 +-------------+-------------+-------------+ -> z / zR
      0             1             2             3
```

On définit le demi-angle de divergence $\theta$ entre l’axe et l’asymptote de $x=W(z)$. Sa tangente vaut $W_0/z_R$. Avec $z_R=\pi W_0^2/\lambda$, on trouve en régime paraxial

$$
\boxed{\theta\simeq\frac{\lambda}{\pi W_0}.}
$$

L’ouverture totale vaut $2\theta$. La divergence croît lorsque la largeur initiale diminue, signature de la **diffraction** déjà rencontrée avec la fente.

### Q13

#### Solution

L’intensité est proportionnelle à $|E_L|^2$. Le facteur de courbure a un module unité et (18) donne

$$
\frac{|K(z)|^2}{|K(0)|^2}=\frac{1}{\sqrt{1+z^2/z_R^2}}.
$$

En notant $I_*=I_L(0,0)$, le profil reste **gaussien** à chaque cote,

$$
\boxed{I_L(x,z)=I_*\frac{W_0}{W(z)}\exp\!\left(-\frac{2x^2}{W(z)^2}\right).}
$$

Les deux coupes demandées sont

$$
I_L(x,0)=I_*e^{-2x^2/W_0^2}.
$$

$$
I_L(x,z_R)=\frac{I_*}{\sqrt 2}\,e^{-x^2/W_0^2}.
$$

Les étoiles représentent le profil au col, les ronds celui à la distance de Rayleigh et les dièses les recouvrements à la résolution du tracé.

```text
      I / I*
    1                           *****
                              *** | ***
                             **   |   **
                            **    |    **
                           **ooooooooooo**
                          *#oo    |    oo#*
  1/2                    ##o      |      o##
                       o##        |        ##o
                     oo#*         |         *#oo
                   ooo**          |          **ooo
                ooo ***           |           *** ooo
           ooooo*****             |             *****ooooo
    0 +-------------+-------------+-------------+-------------+ -> x / W0
      -2           -1             0             1             2
```

De $0$ à $z_R$, le rayon à $1/e^2$ du maximum est multiplié par $\sqrt 2$ et la hauteur divisée par $\sqrt 2$.

Le changement de variable $x/W(z)$ montre que l’aire sous la courbe, proportionnelle à la puissance par unité de longueur selon $y$, est conservée.

### Q14

#### Solution

Pour $z\gg z_R$, on a $R(z)\sim z$. D’autre part, pour $|x|\ll z$, la distance à l’origine $r=\sqrt{x^2+z^2}$ se développe en

$$
r=z+\frac{x^2}{2z}+O\!\left(\frac{x^4}{z^3}\right).
$$

À l’ordre paraxial et en champ lointain, on reconnaît donc la phase radiale

$$
\boxed{e^{ikz}e^{ikx^2/(2R(z))}\simeq e^{ikr}.}
$$

Les fronts sont approximativement des arcs de cercle de rayon $R(z)\simeq z$ dans le plan étudié, donc **cylindriques** pour la nappe invariante selon $y$. Près du col, $R(z)\sim z_R^2/z$ devient très grand. Les fronts sont quasi plans et la courbure s’annule au col.

En reprenant $\lambda=600\,\mathrm{nm}$ de la partie II dans $z_R=\pi W_0^2/\lambda$, on obtient

| Rayon au col $W_0$ | Distance de Rayleigh $z_R$ |
|---|---|
| $100\,\mu\mathrm m$ | $5\,\mathrm{cm}$ |
| $1\,\mathrm{mm}$ | $5\,\mathrm m$ |

## IV — Moment dipolaire d’un atome et d’une assemblée d’atomes

## IV.A — Modèle d’atome — l’électron élastiquement lié

### Q15

#### Solution

La charge positive enfermée dans une sphère concentrique de rayon $r<R_0$ vaut $e(r/R_0)^3$. Par symétrie sphérique, son champ est radial et de norme constante sur cette surface. Le théorème de Gauss appliqué à la distribution positive donne

$$
4\pi r^2 E_+(r)=\frac{e}{\varepsilon_0}\frac{r^3}{R_0^3}.
$$

En multipliant le champ au point $\vec r_e$ par la charge $-e$, on trouve la force de rappel

$$
\boxed{\vec F_{\mathrm{el}}=-\frac{e^2}{4\pi\varepsilon_0 R_0^3}\,\vec r_e.}
$$

La raideur vaut $k_{\mathrm{el}}=e^2/(4\pi\varepsilon_0R_0^3)$. On définit la pulsation propre par $k_{\mathrm{el}}=m_e\omega_0^2$, soit

$$
\boxed{\omega_0=\sqrt{\frac{e^2}{4\pi\varepsilon_0m_eR_0^3}}.}
$$

Avec $R_0=5\times10^{-11}\,\mathrm m$, on obtient

$$
\boxed{\omega_0\simeq 4\times10^{16}\,\mathrm{rad\,s^{-1}}.}
$$

## IV.B — Établissement du moment dipolaire de l’atome

### Q16

#### Solution

La variation maximale de phase sur le diamètre est $2kR_0$, soit $4\pi R_0/\lambda$. Pour une longueur d’onde visible de quelques centaines de nanomètres, elle est de l’ordre de $10^{-3}\,\mathrm{rad}$. Les deux champs de l’onde plane ont la même phase spatiale. **Leurs amplitudes complexes sont pratiquement uniformes à l’échelle de l’atome.**

### Q17

#### Solution

Dans le champ uniforme, les deux charges opposées subissent des forces électriques extérieures de même amplitude. Les forces mutuelles sont également opposées. Les accélérations sont donc, à cet ordre, inversement proportionnelles aux masses. À pulsation imposée, l’amplitude du déplacement est celle de l’accélération divisée par $\omega^2$. La masse du noyau étant très supérieure à $m_e$, **le déplacement du noyau est négligeable** devant celui de l’électron.

### Q18

#### Solution

Pour une onde plane progressive dans le vide, $B_0=E_0/c$. À la vitesse $v$, la norme de la force magnétique est majorée par $evB_0$. En la comparant à l’amplitude de la force électrique, on obtient

$$
\frac{F_{\mathrm{mag}}}{eE_0}\leq\frac{v}{c}.
$$

L’électron étant non relativiste, **la contribution magnétique est négligeable** dans l’équation de son mouvement.

### Q19

#### Solution

Le principe fondamental de la dynamique appliqué à l’électron fait intervenir le rappel, le frottement $-m_e\Gamma\dot{\vec r}_e$ et la force excitatrice $-e\vec E(O,t)$. En divisant par $m_e$, il vient

$$
\boxed{\ddot{\vec r}_e+\Gamma\dot{\vec r}_e+\omega_0^2\vec r_e=-\frac{e}{m_e}\vec E(O,t).}
$$

### Q20

#### Solution

En régime sinusoïdal forcé, les deux dérivées temporelles successives multiplient l’amplitude par $-i\omega$ puis, au total, par $-\omega^2$. Posons

$$
L(\omega)=\omega_0^2-\omega^2-i\Gamma\omega.
$$

L’amplitude de déplacement et le moment dipolaire complexe associé sont alors

$$
\boxed{\vec r_{e,0}=-\frac{e}{m_e L(\omega)}\,\vec E_0.}
$$

$$
\boxed{\vec d_{\mathrm{at}}(t)=\frac{e^2}{m_e L(\omega)}\,\vec E_0 e^{-i\omega t}.}
$$

On a utilisé $\vec d_{\mathrm{at}}=-e\vec r_e$. Le moment physique est la partie réelle de cette expression. On note $\alpha_{\mathrm{at}}=e^2/(m_eL(\omega))$ la polarisabilité atomique.

## IV.C — Moment dipolaire d’une sphère diélectrique et indice optique

### Q21

#### Solution

Dans un volume $\mathrm dV$, les $N\,\mathrm dV$ atomes équivalents ont le même moment dipolaire local. Le moment par unité de volume est donc

$$
\boxed{\vec P(\vec r,t)=N\vec d_{\mathrm{at}}(\vec r,t).}
$$

Le coefficient de proportionnalité entre $\vec P$ et $\vec E$ vaut ainsi $N\alpha_{\mathrm{at}}$. Son identification à $\varepsilon_0(n^2-1)$ donne

$$
\boxed{n^2=1+\frac{Ne^2}{\varepsilon_0m_e(\omega_0^2-\omega^2-i\Gamma\omega)}.}
$$

### Q22

#### Solution

Dans le domaine indiqué, $\omega/\omega_0$ est au plus de l’ordre de $10^{-1}$. Le terme relatif $\omega^2/\omega_0^2$ est donc au plus de l’ordre du centième. Le terme dissipatif relatif $(\Gamma/\omega_0)(\omega/\omega_0)$ est également petit puisque $\Gamma\ll\omega_0$. À l’ordre dominant, $L(\omega)\simeq\omega_0^2$. Avec Q15,

$$
\boxed{n^2\simeq 1+4\pi N R_0^3.}
$$

**L’indice varie peu dans le visible** pour ce modèle, où la résonance est très au-dessus des pulsations optiques.

### Q23

#### Solution

Chaque atome répond au champ intérieur de (20). Son moment a pour amplitude

$$
\boxed{\vec d_{\mathrm{at}}=\alpha_{\mathrm{at}}\left(\vec E_0-\frac{\vec P}{3\varepsilon_0}\right).}
$$

En multipliant par $N$ et en utilisant Q21, on obtient

$$
\vec P=\varepsilon_0(n^2-1)\vec E_0-\frac{n^2-1}{3}\vec P.
$$

Le coefficient de $\vec P$ après regroupement vaut $(n^2+2)/3$. Par conséquent,

$$
\boxed{\vec P=3\varepsilon_0\frac{n^2-1}{n^2+2}\,\vec E_0.}
$$

### Q24

#### Solution

La polarisation est uniforme à l’échelle de la sphère. Son intégrale sur le volume vaut $\vec D=(4\pi a^3/3)\vec P$. D’où

$$
\boxed{\vec D=4\pi\varepsilon_0a^3\frac{n^2-1}{n^2+2}\,\vec E_0.}
$$

## V — Principe d’une pince optique

## V.A — Forces optiques subies par la bille

## V.A.a — Force radiative de diffusion

### Q25

#### Solution

Notons $\mathcal P$ la puissance moyenne diffusée de (22). Pendant $\mathrm dt$, l’énergie diffusée en moyenne est

$$
\boxed{\mathrm dE=\mathcal P\,\mathrm dt.}
$$

La diffusion étant élastique, chaque photon diffusé porte l’énergie $\hbar\omega$. Leur nombre moyen est donc

$$
\boxed{\mathrm dN=\frac{\mathcal P}{\hbar\omega}\,\mathrm dt.}
$$

### Q26

#### Solution

Les photons diffusés dans des directions opposées se compensent en impulsion. La bille reçoit donc l’impulsion des photons prélevés sur l’onde incidente,

$$
\mathrm d\vec p=\hbar\vec k\,\mathrm dN.
$$

Avec $\vec k=(n_s\omega/c)\vec u$ où $\vec u$ est le vecteur unitaire de propagation, la division par $\mathrm dt$ donne

$$
\boxed{\vec F_d=\frac{n_s\mathcal P}{c}\,\vec u.}
$$

Cette force **pousse la bille vers l’aval**, selon $+\vec e_z$ pour un faisceau dirigé suivant $Oz$.

## V.A.b — Force de gradient

### Q27

#### Solution

La charge positive est fixe et la vitesse de la charge négative vaut $-\dot{\vec\delta}$. La somme des forces de Lorentz instantanées est

$$
\vec F_{\mathrm{Lor}}=q\vec E(\vec r_0,t)-q\vec E(\vec r_-,t)+q\dot{\vec\delta}\times\vec B(\vec r_-,t).
$$

La différence des deux champs électriques donne $(\vec\delta\cdot\nabla)\vec E$ au premier ordre. À pulsation fixée, $\dot{\vec\delta}$ est du premier ordre en amplitude. La correction spatiale de $\vec B$ dans le dernier terme ne contribue donc qu’au second ordre. Avec $\vec D_b=q\vec\delta$ et les champs pris en $\vec r_0$,

$$
\boxed{\vec F_{\mathrm{Lor}}=(\vec D_b\cdot\nabla)\vec E+\dot{\vec D}_b\times\vec B.}
$$

### Q28

#### Solution

Les champs sont ici réels et $E^2=\vec E\cdot\vec E$. En utilisant l’identité donnée puis l’équation de Maxwell-Faraday $\nabla\times\vec E=-\partial_t\vec B$, on trouve

$$
(\vec E\cdot\nabla)\vec E=\frac12\nabla E^2+\vec E\times\partial_t\vec B.
$$

La bille est supposée immobile sur une période et $\vec D_b=A\vec E$. La règle de dérivation d’un produit vectoriel donne donc

$$
\boxed{\vec F_{\mathrm{Lor}}=\frac A2\nabla E^2+A\,\partial_t(\vec E\times\vec B).}
$$

### Q29

#### Solution

Les champs sont $T$-périodiques. Le produit vectoriel a donc la même valeur aux deux extrémités de l’intervalle d’intégration. Sa dérivée a pour moyenne

$$
\left\langle\partial_t(\vec E\times\vec B)\right\rangle_T=\frac{(\vec E\times\vec B)(T)-(\vec E\times\vec B)(0)}{T}.
$$

Cette expression est nulle. Le gradient spatial commute avec la moyenne à position fixée, d’où

$$
\boxed{\vec F_g=\frac A2\nabla\langle E^2\rangle_T.}
$$

## V.B — Piégeage d’une bille diélectrique

### Q30

#### Solution

Posons $b=(m^2-1)/(m^2+2)$ avec $m=n/n_s$. La polarisabilité (25) vaut $A=4\pi\varepsilon_0n_s^2a^3 b$. En remplaçant la moyenne de $E^2$ par $I/(n_s\varepsilon_0c)$ dans Q29, on obtient

$$
\boxed{\vec F_g=\frac{2\pi n_s a^3}{c}\,b\,\nabla I.}
$$

Pour la diffusion, l’amplitude crête du dipôle vérifie

$$
D_{b,0}^2=\frac{2A^2 I}{n_s\varepsilon_0c}.
$$

La substitution dans (22) donne

$$
\mathcal P=\frac{8\pi^3 A^2}{3\varepsilon_0^2\lambda^4}\,I.
$$

Il vient alors par Q26, avec $\lambda$ mesurée dans le vide,

$$
\boxed{\vec F_d=\frac{128\pi^5 n_s^5 a^6}{3c\lambda^4}\,b^2 I\,\vec u.}
$$

### Q31

#### Solution

On prend $\vec u=\vec e_z$ et on note $B$ et $C$ les coefficients de Q30 définis par $\vec F_g=B\nabla I$ et $\vec F_d=CI\vec e_z$.

Pour être rappelée vers l’axe où l’intensité est maximale, la bille doit vérifier $B>0$, donc **$n>n_s$**. À indices égaux les deux forces disparaissent.

En $O$, le gradient est nul alors que la diffusion pousse la bille en aval. **Un équilibre exactement en $O$ exige une poussée de diffusion nulle ou compensée.** Avec un seul faisceau et une diffusion non nulle, il faut chercher un équilibre sur l’axe en aval du col. D’après (27),

$$
F_z(0,0,z)=I(0,0,z)\left(C-\frac{4Bz}{z_R^2+z^2}\right).
$$

La fonction $4z/(z_R^2+z^2)$ croît de zéro à $2/z_R$ entre $0$ et $z_R$, puis décroît. Pour que la résultante passe du sens positif au sens négatif, il faut donc

$$
\boxed{\frac CB<\frac{2}{z_R}.}
$$

En termes physiques, rapportée à l’intensité locale, la force de gradient axiale doit pouvoir dépasser la poussée de diffusion : son maximum vaut $2B/z_R$, atteint en $z=z_R$.

Le premier zéro, avant $z_R$, est stable. Le second est instable. Au seuil, la force ne change pas de signe. Pour un équilibre proche du centre, il suffit que $Cz_R/B\ll1$.

### Q32

#### Solution

Pour une bille plus réfringente que le liquide, chacune des trois composantes de la force de gradient donnée par (28) à (30) tend à ramener la coordonnée correspondante à zéro. Dans un faisceau large, la pente du rappel longitudinal est très faible devant les pentes transverses, alors que la diffusion pousse précisément le long de cet axe. La bille peut rester centrée transversalement tout en s’échappant vers l’aval.

**Une forte focalisation** raccourcit la zone de grande intensité et augmente le gradient axial relativement à l’intensité. Le rappel peut alors vaincre la poussée et assurer le piégeage dans les trois directions.

### Q33

#### Solution

En reportant l’estimation $W_0\simeq\lambda/\pi$ dans $z_R=\pi W_0^2/\lambda$, on obtient

$$
\boxed{z_R\simeq\frac{\lambda}{\pi}.}
$$

À $\lambda=600\,\mathrm{nm}$, cela représente environ $2\times10^{-7}\,\mathrm m$. Dans (27), l’intensité sur l’axe est déjà réduite au quart de $I_0$ à $|z|=z_R$. La demi-étendue axiale utile est donc de l’ordre de $z_R$, comparable à $W_0$. Pour des déplacements égaux près du foyer, le rapport des coefficients de rappel axial et transverse vaut

$$
\frac{\kappa_z}{\kappa_x}=\frac{\lambda^2}{\pi^2W_0^2}.
$$

Il est d’ordre un et les deux directions transverses sont équivalentes. **Les trois rappels sont comparables.**

### Q34

#### Solution

Appelons $P_L$ la puissance du laser. Au foyer, on introduit la distance à l’axe $\rho=\sqrt{x^2+y^2}$. L’intégration de (27) sur le plan transverse donne

$$
P_L=2\pi I_0\int_0^\infty \rho\,e^{-2\rho^2/W_0^2}\,\mathrm d\rho.
$$

La surface effective du faisceau est donc $\pi W_0^2/2$, d’où

$$
\boxed{I_0=\frac{2P_L}{\pi W_0^2}.}
$$

En prenant $W_0\simeq\lambda/\pi$, on estime $I_0\simeq 2\pi P_L/\lambda^2$. Pour $P_L=40\,\mathrm{mW}$ et $\lambda=6\times10^{-5}\,\mathrm{cm}$, on trouve

$$
\boxed{I_0\simeq 7\times10^7\,\mathrm{W\,cm^{-2}}.}
$$

La silice est plus réfringente que l’eau. À $50\,\mathrm{nm}$ en aval, la force de rappel donnée, de l’ordre de $1\,\mathrm{pN}$, domine la poussée de $0{,}2\,\mathrm{pN}$. Au foyer, seule la poussée subsiste. **Il existe donc un équilibre stable** sur l’axe entre ces deux positions, avec rappel transverse.

### Q35

#### Solution

Les dérivées (28) à (30) sont linéaires en chaque coordonnée et de signe opposé au déplacement. Puisque $B>0$, on a localement $F_{g,x}=-\kappa_x x$ et des lois analogues selon $y$ et $z$. Les raideurs sont

$$
\kappa_x=\frac{4BI_0}{W_0^2}.
$$

$$
\kappa_y=\kappa_x.
$$

$$
\kappa_z=\frac{4BI_0}{z_R^2}.
$$

Elles sont du même ordre d’après Q33. Avec les valeurs de force et de déplacement fournies en Q34,

$$
\kappa\simeq\frac{1\,\mathrm{pN}}{50\,\mathrm{nm}}.
$$

$$
\boxed{\kappa\simeq 2\times10^{-5}\,\mathrm{N\,m^{-1}}.}
$$

En assimilant la diffusion à une force constante près du col, le décalage axial $F_d/\kappa_z$ est de l’ordre de $10\,\mathrm{nm}$ vers l’aval.

### Q36

#### Solution

À position, faisceau et solvant fixés, Q30 donne $F_g\propto a^3|b|$ et $F_d\propto a^6b^2$. Pour la silice, doubler le rayon multiplie les forces respectivement par $2^3$ et $2^6$.

Pour le polystyrène de même rayon que la bille initiale, le contraste est multiplié par $0{,}14/0{,}02$, soit $7$. Les facteurs sont alors $7$ et $49$.

| Bille | Force de gradient à l’écart considéré | Force de diffusion |
|---|---|---|
| Silice, $200\,\mathrm{nm}$ | $8\,\mathrm{pN}$ | $\simeq 10\,\mathrm{pN}$ |
| Polystyrène, $100\,\mathrm{nm}$ | $7\,\mathrm{pN}$ | $\simeq 10\,\mathrm{pN}$ |

La diffusion devient comparable au rappel à $50\,\mathrm{nm}$. Le piégeage est moins favorable. Cette comparaison en un point ne suffit pas à exclure tout équilibre. Pour $a=200\,\mathrm{nm}$, l’hypothèse $a\ll\lambda$ est particulièrement fragile.

À profil d’intensité et indices fixés, le rapport $F_d/F_g$ varie comme $\lambda^{-4}$. On privilégie donc **une longueur d’onde plus grande** pour limiter la diffusion relative. Si la largeur du faisceau croît comme $\lambda$, à même position relative dans le faisceau, $I/|\nabla I|$ croît aussi comme $\lambda$. Le rapport décroît encore, en $\lambda^{-3}$, mais le confinement s’affaiblit à puissance fixée.

### Q37

#### Solution

L’énergie potentielle transverse est $\kappa_x x_b^2/2$. L’équipartition à l’équilibre thermique donne pour ce terme quadratique

$$
\frac12\kappa_x\langle x_b^2\rangle=\frac12 k_BT.
$$

La position moyenne étant nulle,

$$
\boxed{\sigma_x=\sqrt{\frac{k_BT}{\kappa_x}}.}
$$

Avec $T=300\,\mathrm K$ et la raideur de Q35, on trouve à un chiffre significatif

$$
\boxed{\sigma_x\simeq 1\times10^{-8}\,\mathrm m.}
$$

L’écart-type est de l’ordre de $10\,\mathrm{nm}$, contre un rayon de $100\,\mathrm{nm}$ et une largeur caractéristique $W_0$ de l’ordre de $200\,\mathrm{nm}$. **Le confinement transverse est satisfaisant** et les fluctuations typiques restent dans le domaine de validité du rappel linéaire.

## Bilan

La diffraction lie la divergence du faisceau à la taille du col. Au voisinage d’un col fortement focalisé, la bille d’indice supérieur à celui du solvant est attirée vers les fortes intensités. Le gradient axial peut alors compenser la poussée de diffusion. Pour la bille de silice de rayon $100\,\mathrm{nm}$, le décalage de l’équilibre et l’écart-type transverse sont tous deux de l’ordre de la dizaine de nanomètres, bien inférieurs à l’étendue du piège.
