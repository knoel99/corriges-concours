# ENS-PSL PC — Physique C 2014 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |

## Présentation du sujet

L'épreuve de six heures sur la mission Planck comporte 86 questions, réparties en quatre parties largement indépendantes. La première relie le spectre du corps noir à l'évolution et aux anisotropies du fond diffus cosmologique. La deuxième modélise l'émission des poussières galactiques et le transfert du rayonnement à travers un nuage. La troisième étudie la résolution angulaire et la réponse du bolomètre de l'instrument HFI. La dernière compare le refroidissement par détente de Joule-Thomson, par évaporation et par dilution.

## I. Le fond diffus cosmologique

### Q1

#### Solution

L'énergie élémentaire est le produit de $I_\nu$ par une surface, une durée, un angle solide et une largeur de bande en fréquence. L'intégration angulaire et le facteur $1/c$ donnent ensuite les unités de $u_\nu$ et $F_\nu$.

| Grandeur | Unité SI |
| --- | --- |
| $I_\nu$ | $\mathrm{W\,m^{-2}\,sr^{-1}\,Hz^{-1}}$ |
| $u_\nu$ | $\mathrm{J\,m^{-3}\,Hz^{-1}}$ |
| $F_\nu$ | $\mathrm{W\,m^{-2}\,Hz^{-1}}$ |

### Q2

#### Solution

Dans la direction $\vec u$, pendant $\mathrm dt$, les photons traversant $\mathrm dA$ occupent un prisme de longueur $c\,\mathrm dt$ et de section projetée $\cos\theta\,\mathrm dA$ pour $\cos\theta>0$. Leur nombre dans les intervalles choisis est le volume du prisme multiplié par $N_\nu(\theta,\phi)\,\mathrm d\nu\,\mathrm d\Omega$. En multipliant par l'énergie $h\nu$ d'un photon, il vient

$$
\mathrm dE_\nu=h\nu\,N_\nu(\theta,\phi)c\cos\theta\,\mathrm dA\,\mathrm dt\,\mathrm d\Omega\,\mathrm d\nu.
$$

L'identification à la définition de $I_\nu$ donne

$$
\boxed{I_\nu=h\nu c\,N_\nu(\theta,\phi)}.
$$

La même relation vaut dans le sens opposé en prenant le flux signé avec la normale $\vec n$.

### Q3

#### Solution

L'isotropie rend $N_\nu$ indépendant de la direction. Son intégrale sur les $4\pi$ stéradians vaut $n_\nu$. Ainsi,

$$
\boxed{I_\nu=\frac{h\nu c}{4\pi}\,n_\nu}.
$$

### Q4

#### Solution

L'intégrale angulaire de $1$ vaut $4\pi$. Avec $z=\cos\theta$, celle de $\cos^2\theta$ vaut $2\pi\int_{-1}^1 z^2\,\mathrm dz$, soit $4\pi/3$. On obtient

$$
\boxed{u_\nu=\frac{4\pi}{c}I_\nu}.
$$

$$
\boxed{p_\nu=\frac{4\pi}{3c}I_\nu}.
$$

Le rapport est le même à toutes les fréquences. Après intégration,

$$
\boxed{p=\frac{u}{3}}.
$$

### Q5

#### Solution

Pour le flux selon $+\vec n$, on intègre sur $0\le\theta\le\pi/2$.

$$
F_\nu^+=2\pi I_\nu\int_0^{\pi/2}\cos\theta\sin\theta\,\mathrm d\theta.
$$

$$
\boxed{F_\nu^+=\pi I_\nu}.
$$

Sur l'autre hémisphère, le flux a le même module et une projection opposée sur $\vec n$.

$$
\boxed{F_\nu^-=-\pi I_\nu}.
$$

Le flux net à travers la surface est donc **nul**. Avec une normale orientée selon $-\vec n$, le flux dans ce sens a pour valeur positive $\pi I_\nu$.

### Q6

#### Solution

Posons $A=3+\beta$. À température fixée, $I_\nu$ est proportionnelle à $x^A/(\mathrm e^x-1)$. Le maximum recherché est intérieur, avec $x>0$. En annulant la dérivée logarithmique,

$$
\frac{A}{x}=\frac{\mathrm e^x}{\mathrm e^x-1}.
$$

Sous la forme demandée, cela donne

$$
\boxed{\mathrm e^x=f_\beta(x)}.
$$

$$
\boxed{f_\beta(x)=\frac{3+\beta}{3+\beta-x}}.
$$

### Q7

#### Solution

Écrivons $x=A-\delta$ avec $\delta$ petit et positif. La relation de Q6 devient

$$
\delta\,\mathrm e^{-\delta}=A\,\mathrm e^{-A}.
$$

Le membre de gauche vaut $\delta+O(\delta^2)$. Comme $\nu=(kT/h)x$, le premier ordre donne

$$
\boxed{\nu_{m,\beta}\simeq\frac{kT}{h}(3+\beta)\bigl(1-\mathrm e^{-(3+\beta)}\bigr)}.
$$

À température fixée, $\nu_{m,\beta}$ augmente avec $\beta$. En effet, $A=x/(1-\mathrm e^{-x})$ est une fonction croissante de $x>0$, puisque $1-(1+x)\mathrm e^{-x}>0$. Pour le corps noir, la formule approchée donne

$$
\boxed{\frac{\nu_{m,0}}{T}\simeq 59{,}4\ \mathrm{GHz\,K^{-1}}}.
$$

La résolution numérique de l'équation exacte donne $x\simeq2{,}8214$, soit $58{,}8\ \mathrm{GHz\,K^{-1}}$.

### Q8

#### Solution

La loi d'émissivité donne $I_\nu=\Lambda\nu^\beta B_\nu(T)$. En utilisant Q5,

$$
F=\frac{2\pi h\Lambda}{c^2}\int_0^\infty \frac{\nu^{3+\beta}}{\mathrm e^{h\nu/(kT)}-1}\,\mathrm d\nu.
$$

Le changement de variable $x=h\nu/(kT)$ fait apparaître l'intégrale $Q(3+\beta)$ et le facteur $(kT/h)^{4+\beta}$.

$$
\boxed{F=\sigma_{\beta,\Lambda}T^{4+\beta}}.
$$

$$
\boxed{\sigma_{\beta,\Lambda} =\frac{2\pi\Lambda k^{4+\beta}}{c^2 h^{3+\beta}}\,Q(3+\beta)}.
$$

### Q9

#### Solution

Pour $\Lambda=1$ et $\beta=0$, le formulaire donne $Q(3)=\pi^4/15$. On en déduit

$$
\sigma=\frac{2\pi^5 k^4}{15c^2h^3}.
$$

$$
\boxed{\sigma\simeq5{,}67\times10^{-8}\ \mathrm{W\,m^{-2}\,K^{-4}}}.
$$

### Q10

#### Solution

Les résultats de Q4 et Q5 donnent $F_\nu^+=cu_\nu/4$. L'intégration spectrale et la loi de Stefan-Boltzmann conduisent à

$$
\boxed{u(T)=\frac{4\sigma}{c}\,T^4}.
$$

### Q11

#### Solution

Les deux courbes partent de l'origine avec une croissance quadratique, culminent et s'éteignent exponentiellement (Q12). Le maximum se décale vers les fréquences élevées proportionnellement à $T$. En outre, $B_\nu(T)$ croît avec $T$ à chaque $\nu>0$, puisque le dénominateur de la loi de Planck décroît. La courbe à $T_2$ est donc au-dessus de celle à $T_1$ partout pour $\nu>0$. Son pic est plus élevé et plus à droite.

```text
Bν
↑
│                  ╭────╮       T₂
│              ╭───╯    ╰────╮
│           ╭──╯             ╰────────╮
│        ╭──╯                         ╰───
│      ╱ ╭────╮       T₁
│    ╱ ╭─╯    ╰──────╮
│  ╱ ╭─╯             ╰────────────────────
└────────────────────────────────────────→ ν
```

### Q12

#### Solution

Aux basses fréquences, $\mathrm e^x-1\simeq x$ pour $x=h\nu/(kT)$. La loi de Rayleigh-Jeans est

$$
\boxed{B_\nu(T)\simeq\frac{2kT\nu^2}{c^2}}.
$$

Aux hautes fréquences, $\mathrm e^x-1\simeq\mathrm e^x$. La loi de Wien est

$$
\boxed{B_\nu(T)\simeq\frac{2h\nu^3}{c^2}\,\mathrm e^{-h\nu/(kT)}}.
$$

### Q13

#### Solution

La densité d'énergie $u(T)$ est uniforme dans l'enceinte. L'énergie du rayonnement s'obtient en l'intégrant sur le volume.

$$
\boxed{U(T,V)=u(T)V}.
$$

### Q14

#### Solution

Avec le travail de pression reçu $-p\,\mathrm dV$ et $p=u/3$, le premier principe donne

$$
\delta Q=V\frac{\mathrm du}{\mathrm dT}\,\mathrm dT+(u+p)\,\mathrm dV.
$$

Puisque $u$ est proportionnelle à $T^4$,

$$
\boxed{C_V=\frac{4Vu}{T}}.
$$

$$
\boxed{\ell=\frac{4u}{3}}.
$$

Pour une évolution réversible entre états d'équilibre, $\mathrm dS=\delta Q_{\mathrm{rev}}/T$. Il vient

$$
\boxed{\mathrm dS=\frac{4Vu}{T^2}\,\mathrm dT+\frac{4u}{3T}\,\mathrm dV}.
$$

### Q15

#### Solution

À volume fixé, le coefficient de $\mathrm dT$ dans $\mathrm dS$ vaut $16\sigma VT^2/c$. Son intégration de $0$ à $T$, avec $S(0,V)=0$, donne

$$
\boxed{S(T,V)=\frac{16\sigma}{3c}\,VT^3}.
$$

La dérivée à température fixée vaut $16\sigma T^3/(3c)$, conformément au terme en $\mathrm dV$ de Q14.

### Q16

#### Solution

La détente adiabatique réversible conserve l'entropie. Q15 impose donc $VT^3$ constant, d'où

$$
\boxed{T\propto V^{-1/3}}.
$$

Dans l'écriture de Laplace, $TV^{\gamma-1}$ est constant. On lit **$\gamma=4/3$**. Cela donne aussi $pV^{4/3}$ constant puisque $p=u/3$.

### Q17

#### Solution

Comme $V\propto R^3$, Q16 donne $T(t)R(t)$ constant. La normalisation est $R(t_0)=1$. On obtient

$$
T_{\mathrm{CMB}}=T_{\mathrm{LSS}}\left[\frac{\sinh(bt_{\mathrm{LSS}}/t_0)}{\sinh b}\right]^{2/3}.
$$

Le facteur d'échelle à l'émission vaut $7{,}86\times10^{-4}$. La température **donnée par ce modèle vaut $2{,}36\ \mathrm K$**. Pour les questions suivantes, on adopte la valeur imposée $2{,}725\ \mathrm K$.

### Q18

#### Solution

Le maximum de $B_\nu(T_{\mathrm{CMB}})$ est obtenu en multipliant le rapport de Q7 par $T_{\mathrm{CMB}}$. La formule approchée donne $162\ \mathrm{GHz}$ et l'équation exacte donne $160\ \mathrm{GHz}$.

$$
\boxed{\nu_{\max}\simeq1{,}6\times10^{11}\ \mathrm{Hz}}.
$$

### Q19

#### Solution

Les canaux à $143$ et $217\ \mathrm{GHz}$ encadrent le maximum du CMB. Les neuf bandes échantillonnent aussi les deux flancs du spectre. La couverture de fréquences fournit une signature spectrale pour **distinguer le CMB des émissions galactiques**, notamment celle des poussières dans les canaux de haute fréquence.

### Q20

#### Solution

Notons $\mathcal D(\vartheta)=\nu_o/\nu_e$ le facteur Doppler donné. Comme $N_o/N_e=\mathcal D^2$, la relation de Q2 donne

$$
I_o(\nu_o,\vartheta)=\mathcal D^3 B_{\nu_e}(T_{\mathrm{CMB}}).
$$

Avec $\nu_e=\nu_o/\mathcal D$, le préfacteur est $2h\nu_o^3/c^2$. L'exponentielle est évaluée en $h\nu_o/(k\mathcal D T_{\mathrm{CMB}})$. **Le spectre observé est donc celui d'un corps noir** de température directionnelle

$$
\boxed{T(\vartheta)=T_{\mathrm{CMB}}\frac{\sqrt{1-v^2/c^2}}{1-(v/c)\cos\vartheta}}.
$$

### Q21

#### Solution

Le numérateur diffère de $1$ à l'ordre deux en $v/c$. L'inverse du dénominateur donne au premier ordre

$$
\boxed{T(\vartheta)=T_{\mathrm{CMB}}\left(1+\frac{v}{c}\cos\vartheta\right)+O\!\left(T_{\mathrm{CMB}}\frac{v^2}{c^2}\right)}.
$$

La perturbation est proportionnelle à $\cos\vartheta$, positive vers $\vec v$, négative dans la direction opposée et nulle dans le plan perpendiculaire. Cette dépendance angulaire caractérise un **dipôle**.

### Q22

#### Solution

Les deux extrema de température correspondent à $\cos\vartheta=\pm1$. Leur écart vaut $2T_{\mathrm{CMB}}v/c$ au premier ordre. Avec $\Delta T_{\mathrm{dipole}}=6{,}692\ \mathrm{mK}$,

$$
v=\frac{c\,\Delta T_{\mathrm{dipole}}}{2T_{\mathrm{CMB}}}.
$$

$$
\boxed{v\simeq368\ \mathrm{km\,s^{-1}}}.
$$

### Q23

#### Solution

Pour une orbite terrestre traitée comme circulaire, la gravitation solaire fournit l'accélération centripète. Il vient

$$
v_{\mathrm T}=\sqrt{\frac{GM_\odot}{D_{\mathrm T}}}.
$$

$$
\boxed{v_{\mathrm T}\simeq3{,}0\times10^4\ \mathrm{m\,s^{-1}}}.
$$

Pour le mouvement galactique, on divise le périmètre $2\pi D_\odot$ par la période orbitale solaire, soit environ $7{,}26\times10^{15}\ \mathrm s$.

$$
\boxed{v_{\mathrm{Gal}}\simeq2{,}3\times10^5\ \mathrm{m\,s^{-1}}}.
$$

### Q24

#### Solution

À fréquence fixée, $x=h\nu/(kT)$ varie selon $\delta x=-x\,\delta T/T$. Le préfacteur de $B_\nu$ est constant et sa dérivée logarithmique par rapport à $x$ vaut $-\mathrm e^x/(\mathrm e^x-1)$. Au premier ordre,

$$
\boxed{\frac{\delta B_\nu}{B_\nu}=\frac{\delta T_{\mathrm{CMB}}}{T_{\mathrm{CMB}}}\,g\!\left(\frac{h\nu}{kT_{\mathrm{CMB}}}\right)}.
$$

$$
\boxed{g(x)=\frac{x}{1-\mathrm e^{-x}}}.
$$

À $143\ \mathrm{GHz}$, $x\simeq2{,}52$ et $g(x)\simeq2{,}74$. Pour une fluctuation relative de température de $10^{-5}$, **la fluctuation relative d'intensité vaut environ $2{,}7\times10^{-5}$**.

## II. L'émission thermique des poussières de la Galaxie

### Q25

#### Solution

Dans $\mathrm d I_\nu/I_\nu=-\sigma_\nu n_d\,\mathrm ds$, le membre de gauche est sans dimension. Comme $n_d$ est une densité volumique,

$$
\boxed{[\sigma_\nu]=\text{longueur}^2}.
$$

L'unité SI de la section efficace est le $\mathrm m^2$.

### Q26

#### Solution

Dans un milieu homogène, $\sigma_\nu n_d$ est constant. L'intégration de $\mathrm d I_\nu/I_\nu=-\sigma_\nu n_d\,\mathrm ds$ avec la condition d'entrée donne

$$
\boxed{I_\nu(s)=I_\nu(0)\,\mathrm e^{-\tau_\nu(s)}}.
$$

L'épaisseur optique $\tau_\nu(s)=\sigma_\nu n_d s$ est sans dimension.

### Q27

#### Solution

À la fréquence maximale, de l'ordre de $1\ \mathrm{THz}$, la longueur d'onde minimale est $c/\nu_{\max}\simeq300\ \mathrm{\mu m}$. Elle dépasse $100\ \mathrm{\mu m}$ et reste très supérieure au plus grand rayon indiqué pour les grains, de l'ordre de $0{,}3\ \mathrm{\mu m}$. **La loi d'émissivité à grande longueur d'onde s'applique sur toute la bande de Planck.**

### Q28

#### Solution

Avec $T_d=17\ \mathrm K$, on applique la formule de Q7 au produit $\varepsilon_\nu B_\nu(T_d)$.

$$
\nu_{m,\beta}\simeq\frac{kT_d}{h}(3+\beta)\bigl(1-\mathrm e^{-(3+\beta)}\bigr).
$$

| Indice $\beta$ | Fréquence au maximum |
| --- | --- |
| $1$ | $1{,}39\ \mathrm{THz}$ |
| $2$ | $1{,}76\ \mathrm{THz}$ |

Les maxima correspondent respectivement à des longueurs d'onde d'environ $216$ et $170\ \mathrm{\mu m}$.

### Q29

#### Solution

Le flux spectral sortant par unité de surface vaut $\pi I_\nu$ d'après Q5. Il est uniforme sur la sphère de surface $4\pi a^2$. Avec $I_\nu=\varepsilon_0 a\nu^\beta B_\nu(T_d)$, la puissance spectrale du grain vérifie

$$
\boxed{\mathrm dP_e=4\pi^2a^3\varepsilon_0\,\nu^\beta B_\nu(T_d)\,\mathrm d\nu}.
$$

### Q30

#### Solution

Dans le modèle d'émissivité donné, on intègre Q29 sur toutes les fréquences. On peut aussi multiplier le flux de Q8, avec $\Lambda=\varepsilon_0a$, par la surface du grain. Il vient

$$
\boxed{P_e(a,T_d,\beta)=\frac{8\pi^2a^3\varepsilon_0 k^{4+\beta}}{c^2 h^{3+\beta}}\,Q(3+\beta)\,T_d^{4+\beta}}.
$$

### Q31

#### Solution

Le flux sortant de l'étoile est $\sigma T_\star^4$. Sa puissance totale est ce flux multiplié par la surface de l'étoile.

$$
\boxed{P_\star=4\pi R_\star^2\sigma T_\star^4}.
$$

### Q32

#### Solution

À la distance $d$, la puissance stellaire se répartit sur une sphère de surface $4\pi d^2$. Le grain intercepte un faisceau de section $\pi a^2$ et l'absorbe avec une efficacité supposée égale à $1$. Ainsi,

$$
P_a=\pi a^2\frac{P_\star}{4\pi d^2}.
$$

$$
\boxed{P_a=\pi\sigma T_\star^4\left(\frac{aR_\star}{d}\right)^2}.
$$

### Q33

#### Solution

À l'équilibre thermique, $P_e=P_a$. On simplifie par $a^2$ et on remplace $\sigma$ par l'expression de Q9, sous la forme $\sigma=2\pi k^4Q(3)/(c^2 h^3)$. Il reste

$$
T_d^{4+\beta}=\frac{Q(3)}{4\varepsilon_0Q(3+\beta)}\left(\frac hk\right)^\beta \frac{T_\star^4}{a}\left(\frac{R_\star}{d}\right)^2.
$$

D'où la forme demandée,

$$
\boxed{T_d=C_\beta\left[\frac{T_\star^4}{a}\left(\frac{R_\star}{d}\right)^2\right]^{1/(4+\beta)}}.
$$

$$
\boxed{C_\beta=\left[\frac{Q(3)}{4\varepsilon_0Q(3+\beta)} \left(\frac hk\right)^\beta\right]^{1/(4+\beta)}}.
$$

### Q34

#### Solution

Dans Q33, on prend $a=10^{-7}\ \mathrm m$, $R_\star=1{,}33\times10^9\ \mathrm m$ et $d=1{,}50\times10^{12}\ \mathrm m$. Avec $\beta=2$ et $T_\star=9700\ \mathrm K$, **la température calculée dans le modèle** est

$$
\boxed{T_d\simeq3{,}6\times10^2\ \mathrm K}.
$$

### Q35

#### Solution

Le grain est placé près d'une étoile chaude et lumineuse. Le flux reçu, proportionnel à $T_\star^4(R_\star/d)^2$, est bien plus intense que le champ de rayonnement galactique moyen auquel se rapportent les $10$ à $20\ \mathrm K$ de l'introduction.

La température de Q34 implique aussi, via Q7, un maximum d'émission à une fréquence correspondant à une longueur d'onde d'environ $8\ \mathrm{\mu m}$. Cette valeur sort du domaine de la loi d'émissivité adoptée, qui commence vers $100\ \mathrm{\mu m}$. **Q34 donne une estimation formelle** à cette distance.

### Q36

#### Solution

Pour un agrégat de quelques atomes, l'énergie d'un photon peut représenter une fraction importante de l'énergie interne vibratoire. La capacité thermique est très faible et un événement d'absorption entraîne un échauffement important, suivi d'un refroidissement radiatif avant l'absorption suivante. **Le bilan à température constante est alors inadéquat**. Il faut décrire des absorptions et refroidissements successifs, même si les puissances moyennes se compensent.

### Q37

#### Solution

La puissance totale de Q29 se répartit isotropiquement dans $4\pi$ stéradians. On en prend la fraction $\mathrm d\Omega/(4\pi)$. Comme $\sigma_\nu=\pi a^2\varepsilon_\nu$, il vient

$$
\boxed{\mathrm d^2P_e=\sigma_\nu B_\nu(T_d)\,\mathrm d\Omega\,\mathrm d\nu}.
$$

### Q38

#### Solution

La tranche contient $n_d\,\mathrm dA\,\mathrm ds$ grains. On multiplie la puissance de Q37 par ce nombre, puis on identifie la puissance résultante à $\mathrm d I_\nu^+\,\mathrm dA\,\mathrm d\Omega\,\mathrm d\nu$. La section est perpendiculaire au rayon, donc le facteur de projection vaut $1$.

$$
\boxed{\mathrm d I_\nu^+=\sigma_\nu n_d B_\nu(T_d)\,\mathrm ds}.
$$

### Q39

#### Solution

On ajoute au gain de Q38 la perte par absorption de Q25, proportionnelle à l'intensité déjà présente. Le facteur commun $\sigma_\nu n_d\,\mathrm ds$ est $\mathrm d\tau_\nu$.

$$
\boxed{\frac{\mathrm d I_\nu}{\mathrm d\tau_\nu}=B_\nu(T_d)-I_\nu}.
$$

### Q40

#### Solution

La température des grains est uniforme. L'écart $I_\nu-B_\nu(T_d)$ décroît exponentiellement avec l'épaisseur optique. À la sortie,

$$
\boxed{I_\nu(L)=I_\nu(0)\,\mathrm e^{-\tau_\nu(L)}+ B_\nu(T_d)\bigl(1-\mathrm e^{-\tau_\nu(L)}\bigr)}.
$$

À l'entrée, **$I_\nu(0)=B_\nu(T_{\mathrm{CMB}})$** dans le modèle du CMB moyen. En milieu optiquement épais, l'intensité tend vers $B_\nu(T_d)$. En milieu optiquement mince, le développement au premier ordre donne

$$
\boxed{I_\nu(L)=I_\nu(0)+\bigl[B_\nu(T_d)-I_\nu(0)\bigr]\tau_\nu(L)+O\!\left(\tau_\nu(L)^2\right)}.
$$

### Q41

#### Solution

La contribution émise par les poussières, rapportée au CMB incident, vaut

$$
\frac{I_{\nu,\text{poussières}}}{B_\nu(T_{\mathrm{CMB}})} =\frac{B_\nu(T_d)}{B_\nu(T_{\mathrm{CMB}})}\bigl(1-\mathrm e^{-\tau_\nu(L)}\bigr).
$$

À $143\ \mathrm{GHz}$, le rapport des deux fonctions de Planck est proche de $22{,}9$. Les deux épaisseurs optiques permettent d'employer $1-\mathrm e^{-\tau_\nu(L)}\simeq\tau_\nu(L)$.

| Direction | Émission des poussières rapportée au CMB incident | Modification nette, absorption incluse, rapportée au CMB incident |
| --- | --- | --- |
| Hors du plan galactique | **$4{,}6\times10^{-7}$** | $4{,}4\times10^{-7}$ |
| Vers le centre galactique | **$2{,}3\times10^{-2}$** | $2{,}2\times10^{-2}$ |

La modification nette s'obtient en retranchant la fraction absorbée $1-\mathrm e^{-\tau_\nu(L)}$.

### Q42

#### Solution

**Oui, pour exploiter le ciel jusque dans les régions poussiéreuses.** À $143\ \mathrm{GHz}$, la fluctuation primordiale recherchée est de l'ordre de $2{,}7\times10^{-5}$ en intensité. L'émission des grains est beaucoup plus faible hors du plan pour l'épaisseur proposée, mais atteint près de mille fois cette échelle vers le centre galactique. Sa variation avec la direction peut masquer le signal primordial. Les mesures à plusieurs fréquences permettent d'estimer la contribution des poussières et de la soustraire.

## III. Détection bolométrique

### Q43

#### Solution

En régime permanent sans puissance incidente, le flux thermique $G(T-T_s)$ vers le thermostat est nul.

$$
\boxed{T=T_s}.
$$

### Q44

#### Solution

Le bilan de l'absorbeur est

$$
C\frac{\mathrm dT}{\mathrm dt}=P_0-G(T-T_s).
$$

La température stationnaire et la constante de temps sont données par

$$
\boxed{T_e=T_s+\frac{P_0}{G}}.
$$

$$
\boxed{\tau=\frac CG}.
$$

La solution avec continuité de $T$ et $T(0)=T_s$ est, pour $t\ge0$,

$$
\boxed{T(t)=T_s+\frac{P_0}{G}\bigl(1-\mathrm e^{-t/\tau}\bigr)}.
$$

### Q45

#### Solution

L'absorbeur est à $T_e$ pour $t<0$. Après la coupure, l'écart à la nouvelle température stationnaire $T_s$ suit l'équation homogène et vaut initialement $P_0/G$. Pour $t\ge0$,

$$
\boxed{T(t)=T_s+\frac{P_0}{G}\,\mathrm e^{-t/\tau}}.
$$

### Q46

#### Solution

Le premier point à mi-hauteur est donné par $\mathcal J(u_{1/2})=1/2$, soit $u_{1/2}\simeq1{,}616$ d'après le formulaire. Pour les petits angles, $u_{1/2}\simeq\pi D\nu\theta_{1/2}/c$. La largeur totale est deux fois le rayon angulaire.

$$
\boxed{\psi(\nu)=\frac{bc}{D\nu}}.
$$

$$
\boxed{b=\frac{2u_{1/2}}{\pi}}.
$$

On trouve $b\simeq1{,}03$. Pour $D=1{,}5\ \mathrm m$ et $\nu=143\ \mathrm{GHz}$,

$$
\boxed{\psi\simeq1{,}44\times10^{-3}\ \mathrm{rad}}.
$$

Cela correspond à environ $4{,}95$ minutes d'arc.

### Q47

#### Solution

Le diamètre est maximal à la fréquence basse $0{,}85\nu_0$ et minimal à la fréquence haute $1{,}15\nu_0$. Leur différence vaut

$$
\Delta\psi=\psi(\nu_0)\left(\frac1{0{,}85}-\frac1{1{,}15}\right).
$$

$$
\boxed{\Delta\psi\simeq4{,}4\times10^{-4}\ \mathrm{rad}}.
$$

Cela représente $1{,}5$ minute d'arc, soit environ $31\,\%$ de $\psi(\nu_0)$.

### Q48

#### Solution

Le cône de demi-angle $\psi/2$ couvre l'angle solide

$$
\Omega(\nu)=2\pi\int_0^{\psi/2}\sin\theta\,\mathrm d\theta.
$$

Le terme dominant de $1-\cos(\psi/2)$ vaut $\psi^2/8$. D'où

$$
\boxed{\Omega(\nu)\simeq\frac{\pi\psi(\nu)^2}{4}}.
$$

### Q49

#### Solution

Le télescope balaie un angle $\omega_s\delta t$ pendant le temps d'établissement $\delta t=5\tau$. Il faut que cet angle soit au plus $\psi/2$. On en déduit

$$
\boxed{\tau_{\max}=\frac{\psi}{10\omega_s}}.
$$

### Q50

#### Solution

Une rotation par minute donne $\omega_s=2\pi/(60\ \mathrm s)$, soit environ $0{,}105\ \mathrm{rad\,s^{-1}}$. Avec le diamètre de Q46,

$$
\boxed{\tau_{\max}\simeq1{,}37\ \mathrm{ms}}.
$$

Le temps maximal correspondant entre deux mesures est $5\tau_{\max}\simeq6{,}9\ \mathrm{ms}$.

### Q51

#### Solution

L'alignement permanent impose à Planck la même vitesse angulaire de révolution que la Terre. En assimilant l'orbite terrestre à un cercle de rayon $D_{\mathrm T}$, la gravitation solaire donne

$$
\omega_P=\sqrt{\frac{GM_\odot}{D_{\mathrm T}^3}}.
$$

$$
\boxed{\omega_P\simeq2{,}0\times10^{-7}\ \mathrm{rad\,s^{-1}}}.
$$

C'est un tour par an à la précision des données.

### Q52

#### Solution

Dans le plan orbital, $S$ désigne le Soleil, $T_0$ et $T_1$ deux positions de la Terre, $P_0$ et $P_1$ les positions correspondantes de Planck.

```text
                    P₁
                 ╱
             T₁
          ╱
      ╱    δθP
S ─────────────── T₀ ─────────────── P₀
```

L'axe à suivre tourne de $\omega_P\delta t_P$ entre deux corrections. Chaque orientation fixe de l'axe donne un grand cercle du ciel perpendiculaire à celui-ci. Deux grands cercles successifs sont séparés au maximum de l'angle entre leurs axes, sur l'équateur du plan orbital. Le critère de Shannon limite cet écart à $\psi/2$. On choisit le plus grand pas autorisé pour espacer les corrections.

$$
\boxed{\delta\theta_P=\frac{\psi}{2}}.
$$

$$
\boxed{\delta t_P=\frac{\psi}{2\omega_P}}.
$$

À $143\ \mathrm{GHz}$, cela donne **$7{,}2\times10^{-4}\ \mathrm{rad}$** par correction, soit **environ $1{,}0\ \mathrm h$** entre deux corrections.

### Q53

#### Solution

Un tour de rotation propre balaie les deux moitiés d'un même grand cercle. Lorsque l'axe tourne de $\pi$ autour du Soleil, ses directions couvrent tous les plans de balayage, puisqu'un axe et son opposé donnent le même cercle. Le ciel a donc été couvert en

$$
\boxed{\Delta t_{\mathrm{survey}}=\frac{\pi}{\omega_P}}.
$$

Ce temps vaut environ six mois. La durée nominale annoncée est d'environ $30$ mois. Le modèle donne **environ cinq relevés complets**.

### Q54

#### Solution

La thermistance dissipe une puissance $i_0^2R(T)$ dans l'ensemble à la température $T$. Le bilan devient

$$
C\frac{\mathrm dT}{\mathrm dt}=P_0+\delta P+i_0^2R(T)-G(T-T_s).
$$

En divisant par $G$, avec les grandeurs de Q44, on obtient

$$
\boxed{\tau\frac{\mathrm dT}{\mathrm dt}+T=T_e+\frac{\delta P+i_0^2R(T)}{G}}.
$$

L'équilibre sans perturbation est la solution de

$$
\boxed{T_0=T_e+\frac{i_0^2R(T_0)}{G}}.
$$

### Q55

#### Solution

On écrit $R(T_0+\delta T)\simeq R(T_0)+R'(T_0)\delta T$. Après soustraction du bilan stationnaire, l'équation linéarisée est

$$
C\frac{\mathrm d\delta T}{\mathrm dt}+\bigl[G-i_0^2R'(T_0)\bigr]\delta T=\delta P.
$$

On note $G_{\mathrm{eff}}=G-i_0^2 R'(T_0)$. Pour un équilibre stable, $G_{\mathrm{eff}}>0$ et

$$
\boxed{\tau_e=\frac{C}{G-i_0^2R'(T_0)}}.
$$

### Q56

#### Solution

La résistance décroît avec la température, puisque

$$
R'(T)=-\frac{R(T)}{2T}\sqrt{\frac{T_g}{T}}.
$$

Ainsi $G_{\mathrm{eff}}>0$. Lorsque $\delta P$ s'annule, $\delta T$ décroît exponentiellement vers zéro avec la constante de temps $\tau_e$. **L'équilibre est stable.** À $T_0=0{,}1\ \mathrm K$,

$$
\boxed{R(T_0)\simeq7{,}4\ \mathrm{M\Omega}}.
$$

### Q57

#### Solution

La fluctuation de tension est $\delta V=i_0R'(T_0)\delta T$ au premier ordre. Pour une excitation harmonique, l'équation de Q55 fournit le rapport des amplitudes complexes

$$
\frac{\widetilde{\delta V}}{\widetilde{\delta P}}= \frac{i_0R'(T_0)}{G_{\mathrm{eff}}}\frac{1}{1+\mathrm i\omega\tau_e}.
$$

En prenant le module, on obtient les amplitudes positives vérifiant

$$
\boxed{\frac{|\delta V|}{|\delta P|}=\frac{S_0}{\sqrt{1+(\omega\tau_e)^2}}}.
$$

$$
\boxed{S_0=\frac{|i_0 R'(T_0)|}{G-i_0^2R'(T_0)}}.
$$

Pour un courant $i_0>0$, le gain statique signé est négatif, car la thermistance est moins résistante quand elle chauffe.

### Q58

#### Solution

On évalue $R'(T_0)=-R(T_0)\sqrt{T_g/T_0}/(2T_0)$ à chaque température, puis on emploie les expressions de Q55 et Q57.

| $T_0$ | $R'(T_0)$ en $\mathrm{\Omega\,K^{-1}}$ | $G_{\mathrm{eff}}$ en $\mathrm{W\,K^{-1}}$ | $\tau_e$ | $S_0$ |
| --- | --- | --- | --- | --- |
| $0{,}1\ \mathrm K$ | $-4{,}95\times10^8$ | $5{,}69\times10^{-10}$ | **$1{,}76\ \mathrm{ms}$** | **$8{,}7\times10^8\ \mathrm{V\,W^{-1}}$** |
| $4\ \mathrm K$ | $-24{,}3$ | $7{,}40\times10^{-11}$ | **$13{,}5\ \mathrm{ms}$** | **$3{,}3\times10^2\ \mathrm{V\,W^{-1}}$** |

### Q59

#### Solution

La surface du miroir vaut $A=\pi D^2/4$. Pour une intensité isotrope, la puissance collectée dans la bande $\mathrm d\nu$ est $I_\nu A\Omega(\nu)\,\mathrm d\nu$ dans le modèle de tache adopté. Dans le cône étroit, la projection de la surface du miroir est assimilée à $A$. On multiplie par la transmission $\mathcal T(\nu)$ du filtre et par la fraction absorbée $\eta$. Avec Q46 et Q48,

$$
A\Omega(\nu)\simeq\left(\frac{\pi bc}{4\nu}\right)^2.
$$

Il vient

$$
\boxed{P_0=\eta\left(\frac{\pi bc}{4}\right)^2 \int_0^\infty\frac{I_\nu\,\mathcal T(\nu)}{\nu^2}\,\mathrm d\nu}.
$$

### Q60

#### Solution

On pose $\eta=1$ et on remplace $I_\nu$ par $I_{\nu_0}$ dans la bande. L'intégrale restante de $\nu^{-2}$ est la différence des inverses des bornes.

$$
\boxed{P_0\simeq\left(\frac{\pi bc}{4}\right)^2 I_{\nu_0}\, \frac{\Delta\nu}{\nu_0^2-(\Delta\nu/2)^2}}.
$$

Au premier ordre en $\Delta\nu/\nu_0$, le facteur spectral se réduit à $\Delta\nu/\nu_0^2$.

### Q61

#### Solution

À la fréquence centrale, la loi de Planck à $2{,}725\ \mathrm K$ donne

$$
I_{\nu_0}=B_{\nu_0}(T_{\mathrm{CMB}}).
$$

$$
I_{\nu_0}\simeq3{,}77\times10^{-18}\ \mathrm{W\,m^{-2}\,Hz^{-1}\,sr^{-1}}.
$$

Avec $\Delta\nu=43\ \mathrm{GHz}$ dans Q60,

$$
\boxed{P_0\simeq4{,}8\times10^{-13}\ \mathrm W}.
$$

L'approximation au premier ordre en largeur de bande donne $4{,}7\times10^{-13}\ \mathrm W$.

### Q62

#### Solution

En régime continu, la résolution en tension $\delta V_{\min}\simeq10\ \mathrm{nV}$ correspond à la sensibilité relative

$$
\left(\frac{|\delta P|}{P_0}\right)_{\min}=\frac{\delta V_{\min}}{S_0P_0}.
$$

| $T_0$ | Sensibilité relative calculée |
| --- | --- |
| $0{,}1\ \mathrm K$ | **$2{,}4\times10^{-5}$** |
| $4\ \mathrm K$ | **$6{,}4\times10^1$** |

À $4\ \mathrm K$, la valeur excède largement l'unité. Cette extrapolation de la sensibilité locale indique l'inaccessibilité des petites fluctuations.

### Q63

#### Solution

Dans l'approximation de bande de Q60, la fluctuation de puissance à $143\ \mathrm{GHz}$ suit celle de l'intensité de Q24. Une fluctuation relative de température de $10^{-5}$ donne $|\delta P|/P_0\simeq2{,}7\times10^{-5}$. À $0{,}1\ \mathrm K$, elle produit environ $11\ \mathrm{nV}$ en régime continu et **atteint de peu le seuil de détection**. À $4\ \mathrm K$, elle est très en dessous de ce seuil.

Les valeurs numériques donnent aussi $\tau_e\simeq1{,}76\ \mathrm{ms}$ à $0{,}1\ \mathrm K$, contre $\tau_{\max}\simeq1{,}37\ \mathrm{ms}$ en Q50. La sensibilité statique est donc suffisante de peu, tandis que le critère d'établissement à $5\tau_e$ n'est pas satisfait avec ces paramètres de balayage.

## IV. Architecture cryogénique

### Q64

#### Solution

Pour une mole traversant le tampon, les forces de pression fournissent le travail $P_1v_1$ à l'entrée et $-P_2v_2$ à la sortie. Le tube est calorifugé. En négligeant les variations d'énergie cinétique et de pesanteur dans le montage, le premier principe donne

$$
u_2-u_1=P_1v_1-P_2v_2.
$$

On a ici noté $u_j$ les énergies internes molaires. Par définition de l'enthalpie molaire,

$$
\boxed{h_2=h_1}.
$$

### Q65

#### Solution

L'identité thermodynamique molaire est $\mathrm dh=T\,\mathrm ds+v\,\mathrm dP$. L'expression calorimétrique donnée fournit $T\,\mathrm ds$ pour une évolution réversible entre états d'équilibre voisins. Elle permet donc d'écrire

$$
\mathrm dh=c_p\,\mathrm dT+ \left[v-T\left(\frac{\partial v}{\partial T}\right)_P\right]\,\mathrm dP.
$$

En posant $\mathrm dh=0$,

$$
\boxed{\mu_{\mathrm{JT}}=\frac{Tv}{c_p}\left[ \frac1v\left(\frac{\partial v}{\partial T}\right)_P-\frac1T \right]}.
$$

### Q66

#### Solution

Pour un gaz parfait, $v=RT/P$. À pression fixée, la dérivée par rapport à $T$ vaut $v/T$, d'où

$$
\boxed{\mu_{\mathrm{JT}}=0}.
$$

La température d'un gaz parfait est conservée au cours de la détente isenthalpique.

### Q67

#### Solution

Sur l'isotherme $P=RT/(v-b)-a/v^2$, la pente et la dérivée seconde s'annulent simultanément au point critique.

$$
0=-\frac{RT_c}{(v_c-b)^2}+\frac{2a}{v_c^3}.
$$

$$
0=\frac{2RT_c}{(v_c-b)^3}-\frac{6a}{v_c^4}.
$$

En éliminant $RT_c$, on obtient $2v_c=3(v_c-b)$. On reporte dans la première dérivée puis dans l'équation d'état.

$$
\boxed{v_c=3b}.
$$

$$
\boxed{T_c=\frac{8a}{27Rb}}.
$$

$$
\boxed{P_c=\frac{a}{27b^2}}.
$$

### Q68

#### Solution

On remplace $P$, $v$ et $T$ par leurs expressions en variables réduites, puis on élimine les constantes critiques à l'aide de Q67.

$$
\boxed{\left(P_r+\frac{3}{v_r^2}\right)(3v_r-1)=8T_r}.
$$

Cette relation est la même pour tous les fluides décrits par cette équation d'état. Les paramètres propres à chaque fluide fixent les échelles $P_c$, $v_c$ et $T_c$. C'est la **loi des états correspondants** dans ce modèle.

### Q69

#### Solution

On dérive $P=RT/(v-b)-a/v^2$ à pression fixée.

$$
\left(\frac{\partial v}{\partial T}\right)_P =\frac{R/(v-b)}{RT/(v-b)^2-2a/v^3}.
$$

On insère cette expression dans Q65, puis on utilise $v=3bv_r$ et $T=T_cT_r$. On trouve

$$
\boxed{\mu_{\mathrm{JT}}=\frac{b}{c_p}\, \frac{3v_r(3v_r-1)^2-4T_rv_r^3}{4T_rv_r^3-(3v_r-1)^2}}.
$$

Sur la branche mécaniquement stable, le dénominateur est positif puisque $(\partial P/\partial v)_T<0$. Le numérateur s'annule à

$$
\boxed{T_{r,i}=\frac{27}{4}\left(1-\frac{1}{3v_r}\right)^2}.
$$

### Q70

#### Solution

On substitue $T_{r,i}$ à $T_r$ dans l'équation réduite de Q68.

$$
\boxed{P_{r,i}(v_r)=\frac{9(2v_r-1)}{v_r^2}}.
$$

$$
\boxed{T_{r,i}(v_r)=\frac{27}{4}\left(1-\frac1{3v_r}\right)^2}.
$$

Le graphe à pression positive correspond à $v_r\ge1/2$. La pression d'inversion maximale vaut $9$ pour $v_r=1$, où $T_{r,i}=3$. À pression nulle, la branche basse atteint $T_{r,i}=3/4$ pour $v_r=1/2$ et la branche haute tend vers $T_{r,i}=27/4$ lorsque $v_r\to\infty$.

### Q71

#### Solution

Sur une isenthalpe, $\mathrm dT=\mu_{\mathrm{JT}}\,\mathrm dP$. Une diminution de pression fait donc baisser la température **si $\mu_{\mathrm{JT}}>0$**. Dans le diagramme fourni, la zone de refroidissement se trouve entre les deux branches de la courbe d'inversion. Pour que la température baisse tout au long d'une détente finie, le trajet doit rester dans cette zone.

### Q72

#### Solution

La température supérieure d'inversion est la plus élevée dans la limite $P_r\to0$. De même, l'extrémité de la branche inférieure fixe la température la plus basse de la zone de refroidissement dessinée. Les bornes idéales déduites du diagramme sont

$$
T_{\max,\text{entrée}}=\frac{27}{4}\,T_c.
$$

$$
T_{\min,\mathrm{sortie}}=\frac{3}{4}\,T_c.
$$

| Fluide | Borne supérieure en entrée | Borne inférieure en sortie dans le diagramme |
| --- | --- | --- |
| Hydrogène | **$224\ \mathrm K$** | **$24{,}9\ \mathrm K$** |
| Hélium 4 | **$35{,}0\ \mathrm K$** | **$3{,}89\ \mathrm K$** |

Ces extrema sont les limites à pression réduite nulle. À pression donnée, les bornes se lisent aux intersections avec les branches de Q70. La température effectivement atteinte dépend de l'isenthalpe suivie et des pressions de fonctionnement.

### Q73

#### Solution

La chaleur latente molaire de vaporisation est l'enthalpie nécessaire pour convertir une mole de liquide saturé en une mole de vapeur saturée à la même température. Pour les deux phases coexistantes,

$$
\boxed{L_v(T)=h_g(T)-h_l(T)}.
$$

Comme $g=h-Ts$ et que les enthalpies libres molaires coïncident à l'équilibre,

$$
\boxed{L_v(T)=T\bigl[s_g(T)-s_l(T)\bigr]}.
$$

### Q74

#### Solution

À température et pression communes, l'équilibre impose l'égalité des potentiels chimiques du corps pur, égaux ici à ses enthalpies libres molaires.

$$
\boxed{g_l(T,P_s(T))=g_g(T,P_s(T))}.
$$

### Q75

#### Solution

On différentie Q74 le long de la courbe de coexistence et l'on utilise $\mathrm dg=-s\,\mathrm dT+v\,\mathrm dP$. Il vient

$$
(v_g-v_l)\,\mathrm dP_s=(s_g-s_l)\,\mathrm dT.
$$

En utilisant Q73, on obtient la formule de Clapeyron.

$$
\boxed{\frac{\mathrm dP_s}{\mathrm dT}=\frac{L_v}{T(v_g-v_l)}}.
$$

### Q76

#### Solution

On traite la vapeur comme un gaz parfait, de volume molaire $RT/P_s$, et on néglige le volume molaire du liquide devant ce volume. Avec $L_v$ constante dans le domaine étudié, Q75 donne

$$
\frac{\mathrm d\ln P_s}{\mathrm dT}=\frac{L_v}{RT^2}.
$$

L'intégration à partir de $P_s(T_a)=P_a$ fournit

$$
\boxed{P_s(T)=P_a\,\exp\!\left[-\frac{L_v}{R}\left(\frac1T-\frac1{T_a}\right)\right]}.
$$

La courbe est croissante, passe par $(T_a,P_a)$ et tend exponentiellement vers zéro à basse température dans ce modèle.

```text
Pₛ ↑
   │                        ╱
   │                      ╱
Pₐ ├┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄●
   │               ╭───╯┆
   │  ╭─────────────╯    ┆
   └────────────────────┴────────→ T
                       Tₐ
```

### Q77

#### Solution

Le pompage retire progressivement la vapeur. Une partie du liquide s'évapore pour rétablir l'équilibre à une pression plus basse. L'évaporation consomme de la chaleur latente, prélevée sur le bain et sur le composant en contact. **Le bain et le composant refroidissent, et la quantité de liquide diminue.** Le pompage lent permet de les traiter comme proches de la courbe de saturation pendant cette évolution.

### Q78

#### Solution

Chaque mole vaporisée prélève une énergie $L_v$. Si le débit molaire vaut $\alpha P_s(T)$ avec $\alpha>0$ constant, la puissance de refroidissement est

$$
\boxed{\dot q_E(T)=\alpha L_v P_a\,\exp\!\left[-\frac{L_v}{R}\left(\frac1T-\frac1{T_a}\right)\right]}.
$$

Avec les hypothèses de Q76, cette puissance chute exponentiellement en $1/T$ lors du refroidissement.

### Q79

#### Solution

La pression de saturation étant croissante en $T$, la pression minimale correspond à la température minimale. En posant $P_s(T_{\min})=P_{\min}$ dans Q76,

$$
\boxed{T_{\min}=\left[\frac1{T_a}+\frac{R}{L_v}\ln\!\left(\frac{P_a}{P_{\min}}\right)\right]^{-1}}.
$$

### Q80

#### Solution

On utilise la formule de Q79 avec $P_a/P_{\min}=1013$.

| Fluide | Température minimale |
| --- | --- |
| Hélium 4 | **$1{,}08\ \mathrm K$** |
| Hélium 3 | **$0{,}396\ \mathrm K$** |

L'évaporation d'hélium 3 permet de descendre plus bas dans ces conditions.

### Q81

#### Solution

Le produit $T^{2/3}\exp(-a_1/T)$ est croissant pour $T>0$. La fraction $x_{3,c}$ décroît à partir de $1$, tandis que $x_{3,d}$ croît à partir de $a_2$. Les deux branches se rapprochent vers $T_\lambda\simeq0{,}9\ \mathrm K$, limite de la description à deux phases.

```text
x₃ ↑
1  ●─────╮
   │     ╰─────╮   concentrée
   │           ╰─────╮
   │                 ╰───────●
   │                ╭────────●
   │          ╭─────╯   diluée
a₂ ●──────────╯
   └─────────────────────────┴──→ T
   0                        Tλ
```

À $T_0=0{,}1\ \mathrm K$, les expressions de l'énoncé donnent

$$
\boxed{x_{3,c}(T_0)\simeq0{,}9993}.
$$

$$
\boxed{x_{3,d}(T_0)=0{,}0715}.
$$

À température nulle, les valeurs limites sont

$$
\boxed{\lim_{T\to0^+}x_{3,c}(T)=1}.
$$

$$
\boxed{\lim_{T\to0^+}x_{3,d}(T)=0{,}066}.
$$

Dans l'approximation demandée pour la suite, on assimile les fractions à ces limites.

### Q82

#### Solution

En négligeant les variations de pression, on intègre $\mathrm dh_{3,c}=b_c T\,\mathrm dT$ à partir de $T=0$.

$$
\boxed{h_{3,c}(T)=h_{3,c}(0)+\frac{b_c}{2}\,T^2}.
$$

### Q83

#### Solution

Dans le modèle calorimétrique donné, l'incrément d'entropie molaire est $c_{3,j}(T)\,\mathrm dT/T$ pour chacune des phases $j$. En intégrant avec les entropies nulles à l'origine,

$$
\boxed{s_{3,c}(T)=b_cT}.
$$

$$
\boxed{s_{3,d}(T)=b_dT}.
$$

### Q84

#### Solution

À température et pression communes, le potentiel chimique de chaque isotope doit être le même dans les deux phases. Pour l'hélium 3, le potentiel chimique est son enthalpie libre molaire partielle, ce qui donne

$$
h_{3,c}-Ts_{3,c}=h_{3,d}-Ts_{3,d}.
$$

En remplaçant les entropies à l'aide de Q83 et l'enthalpie concentrée à l'aide de Q82, on obtient

$$
\boxed{h_{3,d}(T)=h_{3,c}(0)+\left(b_d-\frac{b_c}{2}\right)T^2}.
$$

### Q85

#### Solution

Le passage d'une mole d'hélium 3 de la phase concentrée vers la phase diluée absorbe l'enthalpie $h_{3,d}-h_{3,c}$. Avec le débit $\dot n_3$ imposé et le résultat de Q84,

$$
\boxed{\dot q_D(T)=\dot n_3(b_d-b_c)T^2}.
$$

La puissance est positive puisque $b_d>b_c$.

### Q86

#### Solution

Dans la formule de Q85, on remplace $\dot n_3$ par $7\times10^{-6}\ \mathrm{mol\,s^{-1}}$, $b_d-b_c$ par $84\ \mathrm{J\,mol^{-1}\,K^{-2}}$ et $T$ par $0{,}1\ \mathrm K$.

$$
\boxed{\dot q_D(T_0)\simeq5{,}9\ \mathrm{\mu W}}.
$$

**La dilution fournit plusieurs microwatts à $0{,}1\ \mathrm K$.** À cette température, la puissance de refroidissement par évaporation est très inférieure au microwatt selon l'énoncé.

## Bilan

Le spectre de Planck fixe l'échelle des fréquences à observer et relie une fluctuation de température à une fluctuation d'intensité. Le transfert dans un nuage ajoute une émission dépendante de l'épaisseur optique, qui domine les fluctuations recherchées près du centre galactique. La diffraction et le balayage imposent une résolution et un temps de réponse au bolomètre, tandis que le refroidissement à $0{,}1\ \mathrm K$ apporte la sensibilité électrique nécessaire. À cette température, la dilution d'hélium 3 dans l'hélium 4 fournit une puissance frigorifique que le pompage de la vapeur ne permet pas d'obtenir.
