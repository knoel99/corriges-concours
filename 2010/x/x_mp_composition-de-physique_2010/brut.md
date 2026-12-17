# X MP — Composition de physique 2010 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures, sans calculatrice, porte sur la caractérisation de particules et de pores nanométriques. Les trois parties sont indépendantes. La première relie le rayonnement d’un électron aux lois de Guinier et de Porod pour une suspension de particules. La deuxième utilise l’adsorption du diazote pour mesurer une surface spécifique par la méthode BET. La troisième relie la pression de condensation capillaire à la taille des pores par la loi de Kelvin. Les applications numériques sont données à un chiffre significatif, conformément à la consigne du sujet.

## Partie I — Diffusion des rayons X aux petits angles

**I.1 — Interaction d’une onde électromagnétique avec un électron libre**

### Q1

#### Solution

*I.1.1.* À l’ordre retenu, le champ électrique est évalué en $O$. Le principe fondamental de la dynamique donne

$$m_e\ddot{\vec\delta}=-eE_0e^{i\omega t}\vec e_z$$

Avec $\vec\delta=\delta_0e^{i\omega t}\vec e_z$, la dérivée seconde vaut $-\omega^2\vec\delta$. On obtient la solution harmonique demandée avec

$$\boxed{\delta_0=\frac{eE_0}{m_e\omega^2}}$$

### Q2

#### Solution

*I.1.2.* On utilise $I_0=2\times10^8\ \mathrm{W\,m^{-2}}$ et $\omega=2\pi c/\lambda$.

$$\delta_0=\frac{e\lambda^2}{4\pi^2m_ec^2}\sqrt{\frac{2I_0}{\varepsilon_0c}}$$

$$\boxed{\delta_0\simeq2\times10^{-22}\ \mathrm m}$$

$$\boxed{\frac{\delta_0}{\lambda}\simeq2\times10^{-12}}$$

Le déphasage sur le déplacement est borné par $2\pi\delta_0/\lambda\ll1$. De plus, cette solution est polarisée selon $\vec e_z$, perpendiculairement à $\vec k$.

### Q3

#### Solution

*I.1.3.* On compare les deux pulsations.

$$\omega=\frac{2\pi c}{\lambda}$$

$$\omega\simeq2\times10^{19}\ \mathrm{rad\,s^{-1}}$$

$$\omega_0=2\pi cR_\infty$$

$$\omega_0\simeq2\times10^{16}\ \mathrm{rad\,s^{-1}}$$

Ainsi $\omega/\omega_0=1/(\lambda R_\infty)$ est de l’ordre de $10^3$. Le rapport du terme de rappel atomique au terme inertiel est d’ordre $(\omega_0/\omega)^2$, soit $10^{-6}$. **L’approximation de l’électron libre est justifiée dans ce modèle.**

### Q4

#### Solution

*I.1.4.* Ces expressions décrivent le **champ de rayonnement en zone lointaine**. L’extension de la source dipolaire est petite devant la longueur d’onde et le point $M$ est à une distance grande devant la longueur d’onde et la taille de la source. Les termes conservés décroissent en $1/r$.

Le champ mesuré à l’instant $t$ provient du dipôle à l’instant $t-r/c$, car la propagation entre $O$ et $M$ dure $r/c$.

### Q5

#### Solution

*I.1.5.* Puisque $p=-e\delta$, la dérivée seconde du moment scalaire est

$$\ddot p(t)=\frac{e^2E_0}{m_e}e^{i\omega t}$$

En l’introduisant dans le champ rayonné, on trouve

$$\boxed{\vec E_1(M)=\frac{b}{r}E_0e^{i\omega(t-r/c)}\sin\theta\,\vec e_\theta}$$

$$b=\frac{e^2}{4\pi\varepsilon_0m_ec^2}$$

$$\boxed{b\simeq3\times10^{-15}\ \mathrm m}$$

### Q6

#### Solution

*I.1.6.* Une charge $Q$ a une accélération forcée proportionnelle à $Q/m$, où $m$ est sa masse. La dérivée seconde de son moment dipolaire est alors proportionnelle à $Q^2/m$.

Pour un noyau de charge $Ze$ et de masse $m_N\simeq A m_p$, le rapport des amplitudes, dans une direction de rayonnement non nulle, vaut donc

$$\frac{E_{\mathrm{noyau}}}{E_{\text{électron}}}=\frac{Z^2m_e}{m_N}$$

Comme $A\ge Z$, ce rapport est majoré par $Zm_e/m_p$ et $m_p/m_e$ est de l’ordre de $2\times10^3$. Même pour $Z$ de l’ordre de $10^2$, cette borne est de quelques pour cent. **Le champ rayonné directement par le noyau est négligeable devant celui d’un électron.**

**I.2 — Diffusion par un ensemble d’électrons**

### Q7

#### Solution

*I.2.1.* Soit $P_j$ la position moyenne de l’électron $j$. Le schéma représente les trajets vers le détecteur et le projeté orthogonal $H_j$ de $P_j$ sur $OM$.

```text
             Pj ●
                │ ╲
                │    ╲
                │       ╲
                │          ╲
            O ●─●─────────────● M
                Hj
```

Au premier ordre, la distance $P_jM$ est $OM$ diminuée de la projection algébrique $OH_j$.

$$P_jM=r-\vec e_r\cdot\vec r_j+O(\lVert\vec r_j\rVert^2/r)$$

On évalue les amplitudes et les facteurs angulaires au même point lointain. Dans la phase, on conserve la correction linéaire de distance. Si $D$ mesure la taille de l’ensemble, la correction de phase du second ordre est négligeable en champ lointain lorsque $kD^2/r\ll1$. La phase incidente apporte le facteur $e^{-i\vec k\cdot\vec r_j}$ et la propagation ajoute le facteur $e^{ik\vec e_r\cdot\vec r_j}$ par rapport au rayonnement depuis $O$. En sommant les champs,

$$\boxed{\vec E(M)=\vec E_1(M)\sum_{j=1}^N e^{i\vec q\cdot\vec r_j}}$$

$$\vec q=k\vec e_r-\vec k$$

### Q8

#### Solution

*I.2.2.* Les deux vecteurs dont on prend la différence ont la même norme $k$. La loi des cosinus donne $q^2=2k^2(1-\cos\beta)$, d’où

$$\boxed{q=\frac{4\pi}{\lambda}\sin\frac{\beta}{2}}$$

### Q9

#### Solution

*I.2.3.* En zone de rayonnement, le flux moyen d’énergie est radial et sa norme vaut $\varepsilon_0c\lVert\vec E(M)\rVert^2/2$. La puissance recueillie est obtenue en multipliant cette intensité par $r^2\delta\Omega$. En divisant par $I_0\delta\Omega$, on obtient

$$\boxed{\sigma(\vec q)=b^2\sin^2\theta\left|\sum_{j=1}^N e^{i\vec q\cdot\vec r_j}\right|^2}$$

### Q10

#### Solution

*I.2.4.* Le produit par la somme conjuguée fait apparaître les différences $\vec r_{jk}=\vec r_j-\vec r_k$. Les termes $j,k$ et $k,j$ se regroupent.

$$\sigma(\vec q)=(b\sin\theta)^2\left[N+2\sum_{j<k}\cos(\vec q\cdot\vec r_{jk})\right]$$

Pour des distances toutes grandes devant $q^{-1}$ et une répartition aléatoire, les phases relatives se compensent en moyenne. Le terme diagonal subsiste et les intensités s’additionnent.

$$\boxed{\langle\sigma(\vec q)\rangle\simeq N(b\sin\theta)^2}$$

Quand toutes les distances sont petites devant $q^{-1}$, les contributions sont en phase. Les amplitudes s’additionnent et l’intensité est proportionnelle à leur carré.

$$\boxed{\sigma(\vec q)\simeq N^2(b\sin\theta)^2}$$

### Q11

#### Solution

*I.2.5.* Pour sonder une taille $D$, il faut accéder au domaine $qD\sim1$. Avec $D\sim10\ \mathrm{nm}$ et $\lambda=0{,}1\ \mathrm{nm}$, l’approximation des petits angles donne

$$\beta\sim\frac{\lambda}{2\pi D}$$

$$\boxed{\beta\sim9\times10^{-2}\,{}^\circ}$$

Il faut isoler le signal diffusé à environ un dixième de degré du faisceau direct, beaucoup plus intense. La collimation du faisceau et le masquage de son impact au détecteur limitent notamment les angles accessibles.

**I.3 — Diffusion par une suspension diluée de nanoparticules**

### Q12

#### Solution

*I.3.1.* La contribution du fond uniforme de densité $\rho_1$ est négligeable aux $\vec q$ considérés, par hypothèse. Il reste l’excès de densité $\Delta\rho$ à l’intérieur de chaque particule.

Dans l’intégrale d’amplitude, une sphère centrée en $O$ contribue pour $\Delta\rho\,g(\vec q)$, tandis qu’une sphère centrée en $\vec R$ contribue pour $\Delta\rho\,e^{i\vec q\cdot\vec R}g(\vec q)$, par translation. Le facteur de phase ne modifie pas l’intensité d’une particule. Comme les particules diffusent indépendamment, leurs intensités s’additionnent.

$$\boxed{J(\vec q)=\frac{n}{V}b^2(\Delta\rho)^2|g(\vec q)|^2}$$

### Q13

#### Solution

*I.3.2.* On choisit $\vec q$ comme axe polaire, $u$ comme coordonnée radiale et la variable angulaire $t=\cos\vartheta$.

$$g(\vec q)=2\pi\int_0^R u^2\,\mathrm du\int_{-1}^1 e^{iqut}\,\mathrm dt$$

$$g(\vec q)=\frac{4\pi}{q}\int_0^R u\sin(qu)\,\mathrm du$$

Avec $x=qR$, l’intégrale donnée conduit à

$$\boxed{g(\vec q)=\frac{4\pi}{q^3}\bigl(\sin x-x\cos x\bigr)}$$

### Q14

#### Solution

*I.3.3.* Le développement au voisinage de $x=qR=0$ donne

$$\sin x-x\cos x=\frac{x^3}{3}-\frac{x^5}{30}+o(x^5)$$

Comme $V_P=4\pi R^3/3$, il vient

$$\frac{g(\vec q)}{V_P}=1-\frac{x^2}{10}+o(x^2)$$

$$\frac{|g(\vec q)|^2}{V_P^2}=1-\frac{x^2}{5}+o(x^2)$$

C’est le développement au même ordre de $e^{-x^2/5}$. En reportant dans Q12, on retrouve la loi de Guinier à l’ordre $(qR)^2$.

$$\boxed{J_G(\vec q)=\frac{n}{V}b^2(\Delta\rho)^2V_P^2e^{-(qR)^2/5}}$$

### Q15

#### Solution

*I.3.4.* Avec $S=4\pi nR^2$, on réécrit exactement Q12–Q13 sous la forme

$$J(\vec q)=\frac{4\pi b^2(\Delta\rho)^2S}{Vq^4}\left[\cos(qR)-\frac{\sin(qR)}{qR}\right]^2$$

À grand $qR$, le crochet au carré vaut $\cos^2(qR)+O(1/(qR))$.

$$\boxed{J(\vec q)=\frac{4\pi b^2(\Delta\rho)^2S}{Vq^4}\left[\cos^2(qR)+O\!\left(\frac{1}{qR}\right)\right]}$$

À facteur oscillant près, $J$ est proportionnelle à la surface totale $S$, pour $V$ fixé.

### Q16

#### Solution

*I.3.5.* Une dispersion de rayons de largeur $\Delta R$ produit une dispersion des phases de l’ordre de $q\Delta R$. Si la distribution de tailles est suffisamment étalée pour couvrir plusieurs périodes et que $qR\gg1$ pour les tailles qui contribuent, la moyenne pondérée par les surfaces ramène $\cos^2(qR)$ à $1/2$. En notant $S$ la somme des surfaces de toutes les particules,

$$\boxed{J_P(\vec q)\simeq\frac{2\pi b^2(\Delta\rho)^2S}{Vq^4}}$$

### Q17

#### Solution

*I.3.6.* Le texte extrait donne les axes. Le tracé de la figure 2 du PDF fourni, page 4, distingue trois domaines.

- Aux plus petits $q$, la forte décroissance traduit la diffusion à l’échelle des amas.
- L’épaulement vers $q\sim10^{-2}\ \mathrm{nm^{-1}}$ correspond au régime de Guinier des particules primaires, avec un recouvrement entre les régimes.
- Entre environ $0{,}1$ et $1\ \mathrm{nm^{-1}}$, la pente est voisine de $-4$ dans le plan doublement logarithmique, signature du régime de Porod des interfaces. La courbe s’aplatit à l’extrémité de la plage mesurée.

Dans le régime de Guinier des particules, le tracé de $\ln(J/J_*)$ en fonction de $q^2$ a une pente $m_G$, avec $J_*$ une intensité de référence. Le rayon s’en déduit par

$$R=\sqrt{-5m_G}$$

On peut estimer cette pente par $\ln(J_2/J_1)/(q_2^2-q_1^2)$. Sur l’épaulement, on lit environ $J_1=4\times10^5\ \mathrm{cm^{-1}}$ à $q_1=0{,}015\ \mathrm{nm^{-1}}$. À $q_2=0{,}030\ \mathrm{nm^{-1}}$, on lit $J_2=2\times10^5\ \mathrm{cm^{-1}}$.

La pente donne un rayon $R\simeq7\times10^1\,\mathrm{nm}$. Le coude vers quelques $10^{-2}\ \mathrm{nm^{-1}}$ donne le même ordre via $qR\sim1$.

Le diamètre vaut $D=2R$.

$$\boxed{D\sim10^2\ \mathrm{nm}}$$

La lecture donne un ordre de grandeur, car la pente est prise dans un domaine de raccordement où $qR$ est déjà de l’ordre de l’unité.

## Partie II — Isotherme d’adsorption

**II.1 — Modèle de Langmuir de l’adsorption monocouche**

### Q18

#### Solution

*II.1.1.* Dans la couche condensée idéale, les activités des sites occupés et vides valent respectivement $\tau$ et $1-\tau$. Pour la molécule dans le gaz parfait, l’activité vaut $p/p_0$. La loi d’action de masse donne

$$\boxed{K(T)=\frac{\tau}{(1-\tau)(p/p_0)}}$$

### Q19

#### Solution

*II.1.2.* L’adsorption exothermique a une enthalpie standard $\Delta_{\mathrm r}H^0<0$. D’après la loi de Van ’t Hoff,

$$\frac{\mathrm d\ln K}{\mathrm dT}=\frac{\Delta_{\mathrm r}H^0}{R_{\mathrm{GP}}T^2}$$

Si $\Delta_{\mathrm r}H^0$ est indépendante de $T$, l’intégration depuis une température $T_*$ donne

$$K(T)=K(T_*)\exp\!\left[-\frac{\Delta_{\mathrm r}H^0}{R_{\mathrm{GP}}}\left(\frac1T-\frac1{T_*}\right)\right]$$

**La constante d’équilibre diminue quand la température augmente.**

### Q20

#### Solution

*II.1.3.* L’équation d’équilibre s’écrit $\tau=ap(1-\tau)$. On en tire

$$\boxed{\tau(p)=\frac{ap}{1+ap}}$$

La pente est $a/(1+ap)^2$ et la dérivée seconde vaut $-2a^2/(1+ap)^3$.

La courbe part de l’origine avec une pente $a$, passe par le point de coordonnées $p=1/a$ et $\tau=1/2$, puis s’approche de l’asymptote $\tau=1$. La portion physique de l’isotherme est limitée aux pressions inférieures à $p_s$.

```text
τ
1   · · · · · · · · · · · · · ·  asymptote
│                      _______
│               ______/
│          ____/
½        ●/
│    ___/
│ __/
0/───────┴───────────────────── p
         1/a
```

La figure 3 du PDF présente une augmentation marquée de la pente vers $p/p_s\simeq0{,}8$ à $0{,}9$. **La concavité de l’isotherme de Langmuir exclut cette accélération et rend le modèle monocouche insuffisant pour décrire la courbe entière.**

**II.2 — Théorie BET (Brunauer, Emmett et Teller) de l’adsorption multicouche**

### Q21

#### Solution

*II.2.1.* La première molécule se lie au solide. À partir de la deuxième, elle se lie au diazote déjà adsorbé. Le modèle suppose la même interaction dans toutes les couches supérieures, assimilées à du liquide, d’où un coefficient $b$ commun. La normalisation impose $\theta_0>0$, car une fraction vide nulle annulerait par récurrence toutes les fractions. Pour $p>0$, il faut **$bp<1$**. Au-delà de cette borne ou à la borne elle-même, les fractions $\theta_n$ sont croissantes ou constantes pour $n\geq1$, et leur somme diverge.

### Q22

#### Solution

*II.2.2.* Pour $n\geq1$, on itère la récurrence à partir de $\theta_1=ap\theta_0$.

$$\theta_n=(bp)^{n-1}ap\theta_0$$

Avec $a=Cb$, il vient

$$\boxed{\theta_n=C(bp)^n\theta_0}$$

### Q23

#### Solution

*II.2.3.* Posons $x=bp$. Chaque site appartient à une unique classe de hauteur. La normalisation des fractions et la somme géométrique donnent

$$1=\theta_0\left(1+\frac{Cx}{1-x}\right)$$

$$\boxed{\theta_0=\frac{1-x}{1+(C-1)x}}$$

### Q24

#### Solution

*II.2.4.* Les sites de hauteur $n$ portent $nN_S\theta_n$ molécules. Le taux de couverture, nombre moyen de molécules par site, est donc

$$\tau=\sum_{n=1}^{\infty}n\theta_n$$

En posant $x=bp$, la série du formulaire donne

$$\tau=C\theta_0\frac{x}{(1-x)^2}$$

Après substitution de $\theta_0$,

$$\boxed{\tau=\frac{Cbp}{(1-bp)[1+(C-1)bp]}}$$

Dans le modèle, les couches supérieures assimilées à du liquide peuvent s’épaissir sans borne à l’approche de la liquéfaction à $p_s$. La divergence de $\tau$ se produit pour $bp\to1^-$, d’où **$bp_s=1$**.

### Q25

#### Solution

*II.2.5.* Posons $x=p/p_s$ et $Y=x/[v_A(1-x)]$. Avec $bp_s=1$ et $v_A=v_S\tau$, Q24 donne la droite BET.

$$Y=\frac{1+(C-1)x}{Cv_S}$$

L’ordonnée à l’origine $B$ vaut $1/(Cv_S)$ et la pente $A$ vaut $(C-1)/(Cv_S)$. Par conséquent,

$$C=1+\frac{A}{B}$$

$$v_S=\frac1{A+B}$$

Sur la figure 5 du PDF, on lit $Y\simeq1{,}2\times10^{-3}\,\mathrm{g\,cm^{-3}}$ pour $x\simeq0{,}05$ et $Y\simeq5{,}1\times10^{-3}\,\mathrm{g\,cm^{-3}}$ pour $x\simeq0{,}25$. La pente vaut environ $1{,}9\times10^{-2}\,\mathrm{g\,cm^{-3}}$, et l’ordonnée à l’origine, extrapolée, est de l’ordre de $2\times10^{-4}\,\mathrm{g\,cm^{-3}}$.

$$\boxed{C\sim10^2}$$

$$\boxed{v_S\simeq5\times10^1\,\mathrm{cm^3\,g^{-1}}}$$

La capacité monocouche $v_S$, exprimée en volume de gaz aux conditions standard, représente $v_SN_A/V_M$ molécules par gramme et chaque molécule occupe une aire $s_m$. Ainsi,

$$\Sigma=\frac{v_S}{V_M}N_A s_m$$

Avec $V_M=2{,}5\times10^4\,\mathrm{cm^3\,mol^{-1}}$ et $s_m=1{,}6\times10^{-19}\,\mathrm{m^2}$, on trouve

$$\boxed{\Sigma\simeq2\times10^2\,\mathrm{m^2\,g^{-1}}}$$

## Partie III — Condensation capillaire

### Q26

#### Solution

*III.1.* La différence de pression vérifie $p_G-p_L=2\gamma/r$. La pression est une force par unité de surface, donc $\gamma$ a la dimension d’une pression multipliée par une longueur.

$$\boxed{[\gamma]=\mathsf{M}\mathsf{T}^{-2}}$$

Son unité SI est le newton par mètre.

### Q27

#### Solution

*III.2.* Pour une phase pure, $\mathrm d\mu=v_m\,\mathrm dp$ à température constante. La loi du gaz parfait donne $v_m=R_{\mathrm{GP}}T/p$. En intégrant de $p_0$ à $p_G$, on obtient

$$\boxed{\mu_G(T,p_G)=\mu_G(T,p_0)+R_{\mathrm{GP}}T\ln\frac{p_G}{p_0}}$$

### Q28

#### Solution

*III.3.* La coexistence exige l’égalité des potentiels chimiques du corps pur à la température commune et aux pressions de chaque phase. Avec $p_L=p_G-2\gamma/r$, cette condition s’écrit

$$\boxed{\mu_G(T,p_0)+R_{\mathrm{GP}}T\ln\frac{p_G}{p_0}=\mu_L(T,p_0)+v_L\left(p_G-\frac{2\gamma}{r}-p_0\right)}$$

### Q29

#### Solution

*III.4.* Quand $r$ tend vers l’infini, le saut de pression disparaît. Les deux phases sont alors à la même pression, et la pression de coexistence à la température $T$ est, par définition, $p_s(T)$. Ainsi

$$\mu_G(T,p_s)=\mu_L(T,p_s)$$

### Q30

#### Solution

*III.5.* On retranche le bilan de coexistence en interface plane de celui de la bulle. Les termes de référence s’éliminent, et il reste

$$\boxed{R_{\mathrm{GP}}T\ln\frac{p_G(r)}{p_s}=v_L\left(p_G(r)-p_s-\frac{2\gamma}{r}\right)}$$

### Q31

#### Solution

*III.6.* Posons $x=p_G(r)/p_s$. Le coefficient du terme de pression du liquide dans l’équation divisée par $R_{\mathrm{GP}}T$ vaut

$$\varepsilon=\frac{v_Lp_s}{R_{\mathrm{GP}}T}$$

C’est le rapport entre le volume molaire du liquide et celui de la vapeur saturante idéale. Il est petit dans le régime d’une vapeur diluée, à volume molaire très supérieur à celui du liquide. Pour $0<x\leq 1$, l’inégalité $1-x\leq-\ln x$ montre que $\varepsilon(x-1)$ est négligeable devant $\ln x$. Sur cette branche de condensation, il vient

$$\boxed{p_G(r)\simeq p_s\exp\!\left(-\frac{r_0}{r}\right)}$$

$$\boxed{r_0=\frac{2\gamma v_L}{R_{\mathrm{GP}}T}}$$

### Q32

#### Solution

*III.7.* Le volume molaire du liquide vaut

$$v_L=\frac{M}{\rho}$$

La longueur caractéristique s’en déduit par

$$r_0=\frac{2\gamma M}{\rho R_{\mathrm{GP}}T}$$

Les données en unités SI donnent $r_0\simeq 0{,}96\,\mathrm{nm}$ avant arrondi.

$$\boxed{r_0\simeq 1\,\mathrm{nm}}$$

On interprète les diamètres donnés comme l’ouverture libre $d_{\mathrm{libre}}=2r$ du schéma de la figure 6. Dans ce modèle,

$$\frac{p_G}{p_s}\simeq\exp\!\left(-\frac{2r_0}{d_{\mathrm{libre}}}\right)$$

| Diamètre libre | Rapport $p_G/p_s$ à un chiffre significatif |
|---|---:|
| $5\,\mathrm{nm}$ | $0{,}7$ |
| $10\,\mathrm{nm}$ | $0{,}8$ |
| $100\,\mathrm{nm}$ | $1$ |

Pour $100\,\mathrm{nm}$, le déficit relatif $1-p_G/p_s$ vaut environ $2\,\%$.

### Q33

#### Solution

*III.8.* On prend comme pression représentative de la condensation celle de la zone de pente maximale de la figure 3. Sur le tracé du PDF, on lit $x_c=p_G/p_s\simeq 0{,}84$. L’inversion de la relation de Kelvin donne

$$r=\frac{r_0}{\ln(1/x_c)}$$

Le diamètre du pore inclut la couche adsorbée des deux côtés de l’ouverture libre.

$$d_{\mathrm{pore}}=2\left(\frac{r_0}{\ln(1/x_c)}+e_A\right)$$

On obtient un rayon libre d’environ $5{,}5\,\mathrm{nm}$ et un diamètre d’environ $15\,\mathrm{nm}$ avant arrondi. **Le diamètre moyen est estimé à $2\times10^1\,\mathrm{nm}$ à un chiffre significatif.**

## Bilan

Le facteur de forme sphérique conduit à la loi de Guinier au voisinage de l’origine et à celle de Porod aux grandes valeurs de $qR$. Le modèle de Langmuir décrit une saturation monocouche et la loi BET relie les paramètres d’une droite à la surface spécifique. Le bilan des potentiels chimiques avec le saut de Laplace relie enfin la pression de condensation à l’ouverture libre du pore.
