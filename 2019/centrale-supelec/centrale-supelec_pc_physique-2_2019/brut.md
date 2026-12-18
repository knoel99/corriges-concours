# Centrale-Supélec PC — Physique 2 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

**Films de savon, mousses et son** — Épreuve de 4 heures, calculatrice autorisée. Les trois parties sont indépendantes. La première détermine la célérité du son dans une mousse par une mesure d'onde stationnaire et par la loi de Wood. La deuxième relie la formation, les couleurs et le drainage d'un film à son épaisseur. La troisième explique la stabilisation des films noirs par la compétition entre interactions attractives et répulsives.

## Partie I — Acoustique des mousses

**I.A — Célérité dans l'air et dans l'eau**

### Q1
#### Solution

Le coefficient de $\partial_t^2p$ dans l'équation écrite sous la forme $\partial_x^2p-c_a^{-2}\partial_t^2p=0$ donne

$$\boxed{c_a=\frac{1}{\sqrt{\mu_a\chi_a}}}$$

### Q2
#### Solution

À masse fixée, l'évolution isentropique du gaz parfait de coefficient $\gamma$ constant vérifie $PV^\gamma=\mathrm{constante}$. Sa différentielle donne $\mathrm dV/V=-\mathrm dP/(\gamma P)$. La compressibilité vaut donc $1/(\gamma P)$ ; pour l'équation acoustique linéarisée, on l'évalue au repos :

$$\boxed{\chi_a=\frac{1}{\gamma P_0}}$$

### Q3
#### Solution

Avec $\chi_a=(\gamma P_0)^{-1}$ et $c_a=\sqrt{\gamma P_0/\mu_a}$, on obtient

$$\boxed{\chi_a=7{,}07\times10^{-6}\ \mathrm{Pa^{-1}}}$$

$$\boxed{c_a=343\ \mathrm{m\,s^{-1}}}$$

### Q4
#### Solution

Pour l'eau, $c_e=(\mu_e\chi_e)^{-1/2}$. Avec la compressibilité isentropique fournie :

$$\boxed{c_e\simeq1{,}4\times10^3\ \mathrm{m\,s^{-1}}}$$

**I.B — Réflexion et modes propres du tube ouvert**

### Q5
#### Solution

L'impédance acoustique caractéristique en pression/vitesse est $Z_a=\mu_a c_a$. Pour l'onde se propageant vers les $x$ croissants :

$$\boxed{v_i(x,t)=\frac{p_{i0}}{Z_a}\cos(\omega t-kx)}$$

### Q6
#### Solution

Au bout ouvert, $\underline p_i(L,t)+\underline p_r(L,t)=0$. Pour les vitesses algébriques selon $+\vec u_x$, on a $\underline v_i=\underline p_i/Z_a$ mais $\underline v_r=-\underline p_r/Z_a$, car le sens de propagation est inversé. Ainsi :

$$\boxed{r_p=-1}$$

$$\boxed{r_v=+1}$$

### Q7
#### Solution

L'onde réfléchie a une phase en $+kx$. Le raccordement à l'onde incidente en $L$ fixe sa phase de propagation à $\theta_r=\omega t+kx-2kL$, le signe de réflexion en pression étant écrit séparément. Les champs complexes sont

$$\begin{aligned}
\underline p_r(x,t)&=-p_{i0}\exp(j\theta_r),\\
\underline v_r(x,t)&=\frac{p_{i0}}{Z_a}\exp(j\theta_r).
\end{aligned}$$

En prenant les parties réelles :

$$\begin{aligned}
p_r(x,t)&=-p_{i0}\cos\theta_r,\\
v_r(x,t)&=\frac{p_{i0}}{Z_a}\cos\theta_r.
\end{aligned}$$

### Q8
#### Solution

Posons $A=\omega t-kL$ et $B=k(x-L)$. Les phases de propagation incidente et réfléchie sont $A-B$ et $A+B$. Par différence des cosinus pour la pression et somme pour la vitesse :

$$\boxed{p(x,t)=2p_{i0}\sin(\omega t-kL)\sin k(x-L)}$$

$$\boxed{v(x,t)=\frac{2p_{i0}}{Z_a}\cos(\omega t-kL)\cos k(x-L)}$$

Ce sont des **ondes stationnaires**. En $L$ se trouvent un **nœud de surpression** et un **ventre de vitesse**.

### Q9
#### Solution

L'autre bout ouvert impose $p(0,t)=0$ pour tout $t$. Pour une oscillation non nulle, il faut $\sin(kL)=0$, d'où

$$\boxed{k_n=\frac{n\pi}{L},\qquad n=1,2,\ldots}$$

Le nombre d'onde est pris positif ; $n=0$ ne décrit pas de mode acoustique oscillant.

### Q10
#### Solution

La relation $\lambda_n=2\pi/k_n$ puis la relation $f_n=c_a/\lambda_n$ donnent

$$\boxed{\lambda_n=\frac{2L}{n}}$$

$$\boxed{f_n=\frac{n c_a}{2L}}$$

### Q11
#### Solution

À temps fixé, le profil est $p(x,t)=A_n(t)\sin(n\pi x/L)$. Voici les ordonnées du tracé pour $A_n(t)\ne0$, à relier par des arcs de sinusoïde :

| $x/L$ | $0$ | $1/4$ | $1/2$ | $3/4$ | $1$ |
|---|---:|---:|---:|---:|---:|
| $p/A_1$, mode 1 | 0 | $\sqrt{2}/2$ | 1 | $\sqrt{2}/2$ | 0 |
| $p/A_2$, mode 2 | 0 | 1 | 0 | $-1$ | 0 |

**Mode 1 :** un fuseau. **Mode 2 :** deux fuseaux de signes opposés, séparés par le nœud central.

**I.C — Mesure dans la mousse**

### Q12
#### Solution

Deux nœuds successifs sont distants de $\lambda/2$. Entre le premier et le sixième, il y a cinq intervalles ; leur longueur moyenne est $(x_6-x_1)/5=10{,}0\ \mathrm{cm}$. Donc $\lambda\simeq0{,}200\ \mathrm m$ et

$$\boxed{c_m=f\lambda\simeq40\ \mathrm{m\,s^{-1}}}$$

Les positions intermédiaires sont compatibles avec cet espacement à la précision annoncée. À $200\ \mathrm{Hz}$, le son est environ $8{,}6$ fois plus lent dans la mousse que dans l'air, et bien plus lent que dans l'eau.

### Q13
#### Solution

Il faut que l'échelle d'hétérogénéité soit petite devant l'échelle de variation de l'onde. Ici $\lambda/R\simeq10^4$ et l'épaisseur micrométrique des films est encore inférieure à $R$. **L'approximation de milieu continu est justifiée à cette fréquence.**

**I.D — Loi de Wood**

### Q14
#### Solution

Les masses d'eau et d'air s'additionnent dans le volume total $V$. Avec $V_e=\phi V$ :

$$\boxed{\mu_m=\phi\mu_e+(1-\phi)\mu_a}$$

Les deux contributions valent respectivement $100$ et $1{,}08\ \mathrm{kg\,m^{-3}}$. Ainsi **$\mu_m\simeq\phi\mu_e$**.

### Q15
#### Solution

Sous la même variation de pression $\mathrm dP$ dans les deux phases, de masses fixées, $\mathrm dV_i=-\chi_i V_i\,\mathrm dP$. Le volume total varie de $\mathrm dV_e+\mathrm dV_a$. En divisant par $-V\,\mathrm dP$ :

$$\boxed{\chi_m=\phi\chi_e+(1-\phi)\chi_a}$$

### Q16
#### Solution

Les contributions du liquide et du gaz sont respectivement $\phi\chi_e=4{,}9\times10^{-11}\ \mathrm{Pa^{-1}}$ et $(1-\phi)\chi_a\simeq6{,}36\times10^{-6}\ \mathrm{Pa^{-1}}$. Le gaz assure presque toute la variation de volume :

$$\boxed{\chi_m\simeq\frac{1-\phi}{\gamma P_0}}$$

### Q17
#### Solution

Dans $c_W=(\mu_m\chi_m)^{-1/2}$, on retient l'inertie du liquide et la compressibilité du gaz. Il vient

$$\boxed{c_m\simeq c_W\simeq\sqrt{\frac{\gamma P_0}{\phi(1-\phi)\mu_e}}}$$

### Q18
#### Solution

Pour $\phi=0{,}10$, la formule approchée donne **$c_W\simeq39{,}6\ \mathrm{m\,s^{-1}}$**, contre **$40\ \mathrm{m\,s^{-1}}$** mesurés. L'écart relatif est d'environ $1\,\%$ ; le modèle rend bien compte de la faible célérité observée.

## Partie II — Formation et drainage d'un film de savon plan

**II.A — Quelques résultats préliminaires**

### Q19
#### Solution

À volume de gaz donné, l'équilibre minimise l'énergie interfaciale $\sigma A$. En l'absence de pesanteur appréciable, aucune déformation n'est favorisée par l'énergie de pesanteur. **La sphère minimise l'aire pour ce volume.**

### Q20
#### Solution

Les deux interfaces sphériques contribuent au saut de pression entre le gaz intérieur et le gaz extérieur. Si $R_i$ et $R_e$ sont leurs rayons :

$$P_i-P_e=\frac{2\sigma}{R_i}+\frac{2\sigma}{R_e}$$

Pour un film mince, les rayons sont assimilables à $R$, soit **$P_i-P_e\simeq4\sigma/R$**.

### Q21
#### Solution

Sur le trajet de pression repéré par $A,B,C$, l'air est à $P_{\rm atm}$, ainsi que le liquide au niveau de la surface plane du bain. Au ménisque concave, l'air est côté centre de courbure : la pression du liquide juste sous le ménisque vaut $P_{\rm atm}-2\sigma/R$. En redescendant de $h$ dans le liquide, on regagne $\rho gh$ et on retrouve $P_{\rm atm}$. Ainsi :

$$\boxed{h=\frac{2\sigma}{\rho gR}}$$

### Q22
#### Solution

$\sigma$ est une force par unité de longueur et $\rho g$ une force par unité de volume. Leur quotient est une surface. La longueur capillaire conventionnelle est

$$\boxed{\kappa^{-1}=\sqrt{\frac{\sigma}{\rho g}}}$$

### Q23
#### Solution

Pour l'eau pure, $\sigma_e=0{,}072\ \mathrm{N\,m^{-1}}$. La longueur $\sqrt{\sigma_e/(\mu_e g)}$ vaut

$$\boxed{\kappa^{-1}\simeq2{,}7\ \mathrm{mm}}$$

### Q24
#### Solution

La montée capillaire de Q21 vérifie

$$\boxed{\frac{h}{R}=2\left(\frac{\kappa^{-1}}{R}\right)^2}$$

L'élévation est négligeable **devant le rayon lorsque $R\gg\kappa^{-1}$**, en ordre de grandeur.

**II.B — Formation d'un film plan et observations macroscopiques**

### Q25
#### Solution

$\eta V$ s'exprime en $\mathrm{Pa\,m}$, soit en $\mathrm{N\,m^{-1}}$, comme $\sigma$. **$Ca$ est sans dimension.**

### Q26
#### Solution

La viscosité permet au cadre en mouvement d'entraîner le liquide ; la tension superficielle s'oppose à la déformation de l'interface au raccordement avec le bain. À échelle de longueur $a$ donnée, les contraintes correspondantes sont d'ordres $\eta V/a$ et $\sigma/a$. **$Ca$ mesure donc la compétition qui règle l'entraînement et, par là, l'épaisseur déposée.**

### Q27
#### Solution

Il faut utiliser la tension superficielle **de l'eau savonneuse**. Avec $\sigma_s=0{,}025\ \mathrm{N\,m^{-1}}$ et $V\simeq10^{-2}\ \mathrm{m\,s^{-1}}$, on trouve $Ca\simeq4{,}0\times10^{-4}$ et $\sqrt{\sigma_s/(\mu_e g)}\simeq1{,}6\ \mathrm{mm}$. D'où

$$\boxed{e\simeq2\kappa^{-1}Ca^{2/3}\simeq1{,}7\times10^{-5}\ \mathrm m}$$

L'épaisseur initiale est de l'ordre de la **dizaine de micromètres**.

### Q28
#### Solution

On modélise le film par une lame localement parallèle dont l'épaisseur $e(z)$, pratiquement indépendante de la coordonnée horizontale, croît vers le bas. Pour une longueur d'onde dans le vide $\lambda$, le trajet supplémentaire dans la lame est d'épaisseur optique $2n_s e$. Une seule réflexion introduit un déphasage de $\pi$. La différence de phase en réflexion vaut donc, modulo $2\pi$,

$$\Delta\varphi=\frac{4\pi n_s e}{\lambda}+\pi$$

Il y a minimum réfléchi pour $2n_s e=m\lambda$ et maximum pour $2n_s e=(m+1/2)\lambda$, avec $m$ entier. En lumière blanche, le spectre réfléchi dépend de $e$. **Les lignes d'égale épaisseur sont des franges horizontales de même teinte.**

### Q29
#### Solution

Dans le modèle de la roue, une bande orangée s'interprète par une extinction dans le bleu-indigo, vers $460\ \mathrm{nm}$. Pour une bande rouge, la complémentaire est le bleu-vert, vers $490\ \mathrm{nm}$. La condition d'extinction non triviale est $e=m\lambda_{\rm ext}/(2n_s)$, avec $m\ge1$.

| Teinte réfléchie | Première épaisseur estimée ($m=1$) | Épaisseurs candidates à l'ordre $m$ |
|---|---:|---:|
| Orangée | $164\ \mathrm{nm}$ | $m\times164\ \mathrm{nm}$ |
| Rouge | $175\ \mathrm{nm}$ | $m\times175\ \mathrm{nm}$ |

**Une teinte seule ne détermine pas l'ordre.** Ces estimations identifient une bande spectrale manquante, non une lumière réfléchie monochromatique ; aux ordres élevés, plusieurs extinctions peuvent coexister dans le visible.

### Q30
#### Solution

Du haut vers le bas, $e$ croît. À ordre d'extinction $m$ fixé, $\lambda_{\rm ext}=2n_s e/m$ balaie le spectre **du violet vers le rouge**. Sur la roue, la teinte réfléchie est à l'opposé : en suivant les rayons $400,430,460,490,560,580,620,700\ \mathrm{nm}$ de la radiation retirée, on parcourt approximativement **vert, jaune, orangé, rouge, violet, indigo, bleu, vert**. Il s'agit du cycle idéal par complémentarité, après la zone très mince, sombre. Les maxima monochromatiques d'un même ordre défilent eux aussi du violet au rouge, mais leur couleur n'est pas à elle seule celle du mélange réfléchi.

### Q31
#### Solution

Lorsque $e$ tend vers zéro, le déphasage tend vers $\pi$ pour tout le visible. Les deux ondes réfléchies, d'amplitudes voisines, se compensent presque ; l'écran noir ne renvoie pas de lumière transmise. Pour la tache noire de très faible épaisseur, on est en deçà du premier maximum, même pour le violet :

$$\boxed{e<\frac{\lambda_{\min}}{4n_s}\simeq71\ \mathrm{nm}}$$

C'est une majoration large. Une extinction marquée sur tout le spectre est assurée si $4\pi n_s e/\lambda_{\min}\ll1$ ; le seuil visuel de noirceur n'est pas spécifié.

**II.C — Étude du drainage gravitaire du film**

### Q32
#### Solution

Hors des bords latéraux, il y a invariance suivant $y$. Pour un écoulement incompressible strictement unidirectionnel, $\operatorname{div}\vec v=0$ impose $\partial_z v_z=0$. Le profil est donc **$v_z(x)$**. Lorsque $e$ varie lentement suivant $z$, on utilise ce résultat localement, $e(z)$ étant un paramètre du profil.

### Q33
#### Solution

Les projections transverses de Navier-Stokes donnent un gradient de pression transverse nul pour l'écoulement parallèle. Aux interfaces, la pression égale celle de l'air dans le modèle admis. Celle-ci étant pratiquement constante sur la hauteur du film, **$P\simeq P_{\rm atm}$ dans tout le film**.

### Q34
#### Solution

Prenons $x=0$ au plan médian. En régime stationnaire parallèle, l'accélération est nulle. Suivant $z$ descendant, $\eta v_z''=-\rho g$. Les interfaces rigidifiées imposent $v_z(-e/2)=v_z(e/2)=0$. En intégrant :

$$\boxed{v_z(x)=\frac{\rho g}{2\eta}\left(\frac{e^2}{4}-x^2\right)}$$

### Q35
#### Solution

Le débit descendant est l'intégrale de la vitesse sur la section de largeur $l$ :

$$\begin{aligned}
d_v(z)&=l\frac{\rho g}{2\eta}\int_{-e(z)/2}^{e(z)/2}\left(\frac{e(z)^2}{4}-x^2\right)\mathrm dx,\\
&=\boxed{\frac{l\rho g}{12\eta}\,e(z)^3}.
\end{aligned}$$

### Q36
#### Solution

La masse de la tranche de hauteur $\mathrm dz$ est $\rho l e\,\mathrm dz$. Sa dérivée temporelle vaut $\rho[d_v(z,t)-d_v(z+\mathrm dz,t)]$. Au premier ordre :

$$\boxed{l\,\partial_t e+\partial_z d_v=0}$$

En substituant le débit de Q35 :

$$\boxed{\partial_t e+\frac{\rho g}{4\eta}\,e^2\partial_z e=0}$$

### Q37
#### Solution

La solution constante positive donne un débit descendant non nul jusque sur le bord supérieur. Son maintien nécessiterait une alimentation par le haut, absente pendant le drainage. **Elle décrit l'état initial ou une zone non encore amincie, pas toute l'évolution du film.**

### Q38
#### Solution

Posons $a=\rho g/(4\eta)$. Avec $e=fh$, l'équation devient $fh'+af^2 f'h^3=0$. Dans la zone d'épaisseur positive, on divise par $fh^3$. Il y a égalité d'une fonction de $z$ et d'une fonction de $t$ indépendants ; elles sont donc constantes :

$$\boxed{\frac{\rho g}{4\eta}\,ff'=-h'h^{-3}=C}$$

### Q39
#### Solution

L'intégration de $aff'=C$ donne $f^2(z)=2Cz/a+b$. Le sommet sans apport de liquide a un débit nul, soit $e(0,t)=0$ dans ce modèle idéal ; cela fixe $b=0$. Avec $h(t)=(2Ct)^{-1/2}$ et la racine positive :

$$\boxed{e(z,t)=\sqrt{\frac{4\eta}{\rho g}}\sqrt{\frac zt}}$$

Ainsi **$\alpha=2\sqrt{\eta/(\rho g)}$**.

### Q40
#### Solution

Le raccordement à la zone qui conserve son épaisseur initiale impose $e(z_l,t)=e_0$. Il en résulte

$$\boxed{z_l(t)=\frac{\rho g e_0^2}{4\eta}\,t}$$

La zone amincie occupe $0\le z<z_l$, dans la limite de la hauteur du cadre.

### Q41
#### Solution

À tracer avec $z$ descendant : les deux interfaces sont $x_\pm=\pm(e_0/2)\sqrt{z/z_l}$ jusqu'au raccordement, puis $x_\pm=\pm e_0/2$. La calotte est donc une parabole de sommet $O$. Voici les points du tracé des **deux branches symétriques** :

| $2\vert x\vert /e_0$ (en valeur absolue) | $0$ | $1/2$ | $1$ |
|---|---:|---:|---:|
| $z/e_0$ sur la calotte à $t_1$ | $0$ | $1/40$ | $1/10$ |
| $z/e_0$ sur la calotte à $t_2$ | $0$ | $5/4$ | $5$ |

Au dernier point de chaque branche, prolonger verticalement vers le bas. **La calotte, très aplatie à $t_1$, est étirée vers le bas à $t_2$.**

### Q42
#### Solution

Le front descend **à la vitesse constante $\rho g e_0^2/(4\eta)$**. La pente de l'épaisseur juste en amont du raccordement vaut $e_0/(2z_l)$ ; elle atteint $5$ à $t_1$ et augmente encore vers le sommet. Pour $z_l\lesssim e_0$, l'hypothèse $|\partial_z e|\ll1$ échoue : **le modèle n'est pas réaliste dans la phase initiale**, ni arbitrairement près du sommet.

## Partie III — Film noir

**III.A — Attraction de van der Waals**

### Q43
#### Solution

Plaçons $A$ à l'origine et le demi-espace en $z\ge d$. Une couronne de rayon $s$, de largeur $\mathrm ds$ et d'épaisseur $\mathrm dz$ contient $2\pi n_B s\,\mathrm ds\,\mathrm dz$ molécules à la même distance de $A$. Par additivité :

$$E(d)=-2\pi K n_B\int_d^\infty\mathrm dz\int_0^\infty\frac{s\,\mathrm ds}{(s^2+z^2)^3}$$

L'intégrale radiale vaut $1/(4z^4)$ par le changement de variable $u=s^2+z^2$. L'intégrale de $z^{-4}$ de $d$ à l'infini vaut $1/(3d^3)$. Ainsi :

$$\boxed{E(d)=-\frac{\pi K n_B}{6d^3}}$$

**III.B — Double couche électrostatique**

### Q44
#### Solution

Avec l'origine de l'énergie à séparation infinie, l'énergie potentielle coulombienne dans le vide est

$$\boxed{V(r)=\frac{q_1q_2}{4\pi\varepsilon_0 r}}$$

### Q45
#### Solution

Notons $\varepsilon=\varepsilon_r\varepsilon_0$. Dans l'eau, l'égalité $e^2/(4\pi\varepsilon l_B)=k_BT$ définit

$$\boxed{l_B=\frac{e^2}{4\pi\varepsilon k_BT}}$$

Pour $r\gg l_B$, l'énergie de la paire est petite devant $k_BT$ ; pour $r\ll l_B$, elle est plus grande.

### Q46
#### Solution

Avec $\varepsilon_r=80$ et $T\simeq300\ \mathrm K$, la formule précédente donne

$$\boxed{l_B\simeq7{,}0\times10^{-10}\ \mathrm m\simeq0{,}70\ \mathrm{nm}}$$

### Q47
#### Solution

L'énergie d'un ion dans le potentiel extérieur $\psi$ est $q\psi$, avec le zéro du potentiel pris dans la solution loin du plan :

$$\begin{aligned}
E_{p+}(x)&=e\psi(x),\\
E_{p-}(x)&=-e\psi(x).
\end{aligned}$$

### Q48
#### Solution

Dans la solution, la somme des charges ioniques par unité de volume vaut

$$\boxed{\rho(x)=e\,[c_+(x)-c_-(x)]}$$

### Q49
#### Solution

Posons $u=e\psi/(k_BT)$. Les lois de Boltzmann donnent $\rho=e c_0(\exp(-u)-\exp u)=-2ec_0\sinh u$. L'équation de Poisson $\psi''=-\rho/\varepsilon$ conduit à

$$\boxed{u''=\frac{1}{\lambda_D^2}\sinh u}$$

avec

$$\boxed{\lambda_D=\sqrt{\frac{\varepsilon_r\varepsilon_0 k_BT}{2e^2 c_0}}}$$

En utilisant Q45 :

$$\boxed{\lambda_D=\frac{1}{\sqrt{8\pi l_B c_0}}}$$

### Q50
#### Solution

Pour une concentration molaire $C_s$ exprimée en $\mathrm{mol\,L^{-1}}$, la concentration particulaire de chaque espèce du sel monovalent est $c_0=10^3\mathcal N_A C_s$ en $\mathrm{m^{-3}}$. En appliquant Q49 :

| $C_s$ ($\mathrm{mol\,L^{-1}}$) | $c_0$ ($\mathrm{m^{-3}}$) | $\lambda_D$ |
|---:|---:|---:|
| $10^{-3}$ | $6{,}02\times10^{23}$ | $\simeq9{,}7\ \mathrm{nm}$ |
| $0{,}1$ | $6{,}02\times10^{25}$ | $\simeq0{,}97\ \mathrm{nm}$ |

### Q51
#### Solution

Pour $|e\psi|\ll k_BT$, l'équation se réduit à $\psi''=\psi/\lambda_D^2$. Dans le demi-espace $x\ge0$, le potentiel tend vers zéro dans le volume et vaut $\psi_0$ en $0$. Seule l'exponentielle décroissante en module convient :

$$\boxed{\psi(x)=\psi_0\exp(-x/\lambda_D)}$$

### Q52
#### Solution

Avec $u_0=e\psi_0/(k_BT)$, la substitution dans la loi de Boltzmann donne $c_\pm=c_0\exp[\mp u_0\exp(-x/\lambda_D)]$. À l'ordre de la linéarisation :

$$\boxed{c_\pm(x)\simeq c_0[1\mp u_0\exp(-x/\lambda_D)]}$$

Le plan est négatif, donc $u_0<0$. Allure des courbes, avec une asymptote horizontale commune :

| Courbe | $x=0$ au premier ordre | Sens vers $x>0$ | $x\to\infty$ |
|---|---:|:---:|---:|
| $c_+$ | $c_0(1+\vert u_0\vert )$ | décroissante | $c_0$ par au-dessus |
| $c_-$ | $c_0(1-\vert u_0\vert )$ | croissante | $c_0$ par en dessous |

**$\lambda_D$ est la longueur d'écrantage** : sur cette distance, le module du potentiel et, au premier ordre, les écarts de concentration au volume sont divisés par $\exp(1)$.

**III.C — Énergie d'interaction entre les parois**

### Q53
#### Solution

Quand $D\to0$, $W(D)\to W_0$ tandis que $U(D)\to-\infty$. Le modèle prédit un effondrement sans limite, irréaliste à distance moléculaire. **Il faut faire remonter la courbe aux très petites distances** pour rendre compte de la répulsion de contact des couches moléculaires. Le puits attractif de courte portée a alors un fond à épaisseur non nulle.

### Q54
#### Solution

Une épaisseur stable est un minimum de l'énergie par unité de surface. En venant des grandes épaisseurs, le film peut être arrêté dans un **minimum à distance relativement grande**, par la répulsion des doubles couches : c'est le **film noir commun**. Si la barrière vers les faibles distances est franchie ou absente, le film atteint le **minimum de courte portée** où la répulsion moléculaire arrête l'attraction : c'est le **film noir de Newton**, plus mince.

### Q55
#### Solution

Plus la solution est salée, plus $\lambda_D$ est courte. La répulsion est écrantée à plus faible distance ; elle s'oppose moins efficacement au rapprochement à travers les épaisseurs intermédiaires. **Une forte concentration en sel favorise le film noir de Newton.**

## Bilan

À $200\ \mathrm{Hz}$, les nœuds de pression donnent $c_m\simeq40\ \mathrm{m\,s^{-1}}$ : l'air fournit la compressibilité, l'eau l'essentiel de l'inertie. Le film fraîchement tiré a une épaisseur de l'ordre de $10^{-5}\ \mathrm m$. Son débit gravitaire en $e^3$ explique la progression vers le bas d'une zone amincie, observable par les franges d'égale épaisseur. À l'échelle nanométrique, ce n'est plus le drainage seul qui fixe l'épaisseur : les minima de l'énergie d'interaction distinguent les deux films noirs.
