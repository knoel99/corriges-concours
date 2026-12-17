# X-ENS PSI — Physique PSI 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

La composition de physique (XCR) dure quatre heures. Les calculatrices sont interdites.

Le sujet « Ressorts : Conception, caractérisation, milieu de propagation » comporte 40 questions. La première partie étudie la résistance d’un fil métallique, la raideur d’un ressort hélicoïdal, le revenu thermique et la protection du fer par le zinc. La seconde établit l’équation des ondes longitudinales, modélise les pertes et applique ces résultats à un ressort chargé puis à un ressort vertical comprimé.

## Partie I — Caractérisations et traitements

### I.1°) Caractérisation d’un ressort hélicoïdal

### I.1°) a) Résistance théorique à la rupture du fil métallique

### Q1

#### Solution

La distance $a_0$ correspond à un minimum de l'énergie d'interaction $U$. Au voisinage d'un minimum non dégénéré, le terme linéaire s'annule et le développement donne

$$U(a)-U(a_0)\simeq \frac{1}{2}U''(a_0)(a-a_0)^2$$

La force radiale $-U'(a)$ vaut donc approximativement $-k(a-a_0)$, comme pour un ressort de raideur

$$\boxed{k=U''(a_0)}$$

**L'approximation est valable pour de faibles déplacements** $|a-a_0|\ll a_0$, tant que les termes d'ordre supérieur du développement sont négligeables.

### Q2

#### Solution

La section $S$ compte, dans le modèle, $n=S/a_0^2$ liaisons entre les deux plans. Chaque liaison subit le même allongement $a-a_0$ et les forces s'ajoutent.

$$F=nk(a-a_0)$$

L'énergie élastique emmagasinée entre les deux plans est

$$E_{\mathrm{el}}=\frac{1}{2}nk(a-a_0)^2$$

La rupture crée deux surfaces métal–air d'aire $S$. À la limite de rupture, l'énergie élastique atteint $2\gamma S$, soit

$$\frac{F_{\max}^2}{2nk}=2\gamma S$$

D'où

$$\boxed{F_{\max}=\frac{2S}{a_0}\sqrt{\gamma k}}$$

### Q3

#### Solution

Pour des plans uniformément espacés, la déformation axiale du fil vaut

$$\varepsilon=\frac{a-a_0}{a_0}$$

En divisant la résultante des forces des liaisons par la section, on obtient

$$\sigma=\frac{k(a-a_0)}{a_0^2}$$

Par identification avec $\sigma=E\varepsilon$, il vient

$$\boxed{k=Ea_0}$$

La force limite de la Q2 devient

$$\boxed{F_{\max}=2S\sqrt{\frac{E\gamma}{a_0}}}$$

### Q4

#### Solution

Chaque sommet contribue pour un huitième d'atome et l'atome central appartient à la maille entière. La maille contient ainsi deux atomes de fer. En identifiant les expressions de sa masse,

$$\rho_{\mathrm{Fe}}a_0^3=\frac{2M_{\mathrm{Fe}}}{N_\mathrm A}$$

on en déduit

$$a_0=\left(\frac{2M_{\mathrm{Fe}}}{\rho_{\mathrm{Fe}}N_\mathrm A}\right)^{1/3}$$

$$\boxed{a_0\simeq 2{,}9\times10^{-10}\ \mathrm{m}}$$

Avec $S=5\times10^{-6}\ \mathrm{m^2}$, la formule de la Q3 donne

$$\boxed{F_{\max}\simeq 3{,}8\times10^5\ \mathrm{N}}$$

### Q5

#### Solution

Le modèle prévoit à la rupture une déformation

$$\varepsilon_{\mathrm{rupt}}=\frac{F_{\max}}{ES}$$

soit environ $0{,}36$. À cette déformation, le développement harmonique de la Q1 ne permet plus de décrire correctement la force interatomique. Le modèle suppose également une contrainte uniforme et la rupture simultanée des liaisons sur une section entière. **Une fissure ou un défaut concentre la contrainte localement**, ce qui peut amorcer la rupture et la faire progresser à un effort bien plus faible. En outre, la plasticité, notamment par glissement des dislocations, peut conduire à un amincissement local du fil et invalider la loi élastique linéaire sous forte charge.

### I.1°) b) Raideur

### Q6

#### Solution

En négligeant le poids et en isolant la partie supérieure, l'équilibre des forces donne la résultante des actions de la partie inférieure sur la section $S$.

$$\boxed{\vec R=-\vec F}$$

Au centre $C$ de la section, cette résultante a un moment nul. Soit $A$ le point d'application de $\vec F$. L'équilibre des moments en $C$ impose

$$\vec M_t=-\overrightarrow{CA}\wedge\vec F$$

La force est axiale et sa ligne d'action est à la distance $D/2$ de $C$. Le moment est tangent au cercle moyen du ressort, donc dirigé le long du fil dans l'approximation d'un faible pas. En norme,

$$\boxed{M_t=F\frac{D}{2}}$$

### Q7

#### Solution

On note $R=D/2$ le rayon moyen et $F_\parallel$ la force algébrique, positive en traction. Sur la figure 4, la dénivellation $\mathrm ds$ s'obtient en inclinant de $\mathrm d\alpha$ un segment radial de longueur $R$. Au premier ordre, avec $\mathrm d\alpha$ orienté positivement pour un allongement,

$$\mathrm ds=R\,\mathrm d\alpha$$

Le moment de torsion algébrique correspondant vaut $F_\parallel R$. La loi de torsion donne alors

$$\mathrm d\alpha=\frac{F_\parallel R}{GI_0}\,\mathrm d\ell$$

Dans l'approximation de faible pas, la longueur du fil est $\pi ND$. En intégrant la contribution des tronçons,

$$s=\frac{F_\parallel R^2}{GI_0}\int_{\mathrm{fil}}\mathrm d\ell$$

$$s=\frac{F_\parallel\pi ND^3}{4GI_0}$$

En remplaçant $I_0$ par $\pi d^4/32$, il vient

$$\boxed{s=\frac{8ND^3}{Gd^4}F_\parallel}$$

La raideur de l'ensemble est donc

$$\boxed{k=\frac{Gd^4}{8ND^3}}$$

### Q8

#### Solution

Le diamètre $d$ du fil circulaire s'obtient par

$$d=\sqrt{\frac{4S}{\pi}}$$

$$d\simeq2{,}5\ \mathrm{mm}$$

En exprimant la raideur directement en fonction de l'aire $S$,

$$k=\frac{2G_{\mathrm{Fe}}S^2}{\pi^2ND^3}$$

L'application numérique avec $D=2\times10^{-2}\ \mathrm m$ et $N=100$ donne

$$\boxed{k\simeq5{,}1\times10^2\ \mathrm{N\,m^{-1}}}$$

### I.2°) Traitements complémentaires

### I.2°) a) Traitement thermique de revenu

### Q9

#### Solution

On suppose le ressort isotherme à chaque instant. L'air est maintenu à la température $T_r$. Le coefficient d'échange $\alpha$ et la capacité thermique massique $c_p$ du métal sont constants. On néglige le rayonnement et les échanges avec le tapis. Le premier principe appliqué au ressort, de masse $m_\mathrm{r}$ et de surface exposée $S_\mathrm{ext}$, donne

$$m_\mathrm{r}c_p\frac{\mathrm dT}{\mathrm dt}=\alpha S_\mathrm{ext}(T_r-T)$$

L'écart $T_r-T$ décroît exponentiellement avec la constante de temps

$$\tau=\frac{m_\mathrm{r}c_p}{\alpha S_\mathrm{ext}}$$

Pour la condition initiale $T(0)=T_i$, on obtient

$$T_r-T(t)=(T_r-T_i)\exp(-t/\tau)$$

En imposant $T(t_f)=T_f$ avec $T_i<T_f<T_r$, on retrouve la formule de la figure 5, où $P$ désigne la masse en kilogrammes et où le logarithme est naturel.

$$\boxed{t_f=\frac{m_\mathrm{r}c_p}{\alpha S_\mathrm{ext}}\ln\!\left(\frac{T_r-T_i}{T_r-T_f}\right)}$$

### Q10

#### Solution

Pour un fil circulaire de longueur développée $\ell_\mathrm{fil}$, la surface exposée est approximativement $\pi d\ell_\mathrm{fil}$, en négligeant les extrémités et en supposant la surface latérale exposée à l'air. Le volume vaut $\pi d^2\ell_\mathrm{fil}/4$. On a donc

$$\frac{m_\mathrm{r}}{S_\mathrm{ext}}=\frac{\rho_\mathrm{Fe}d}{4}$$

Les températures et $\alpha$ étant fixés, l'identification de $L/V_0$ à $t_f$ conduit à

$$\boxed{V_0=\frac{4\alpha L}{\rho_\mathrm{Fe}c_p\ln\!\left(\frac{T_r-T_i}{T_r-T_f}\right)}\,d^{-1}}$$

$$\boxed{n=-1}$$

### Q11

#### Solution

Si l'échange à la surface est rapide, on peut assimiler la température de cette surface à celle de l'air. La durée de chauffe est alors gouvernée par la diffusion de la chaleur jusqu'à l'axe du fil, sur une distance de l'ordre de son rayon. La diffusivité thermique du fer vaut

$$D_\mathrm{th}=\frac{\lambda_\mathrm{Fe}}{\rho_\mathrm{Fe}c_p}$$

Dans l'équation de la chaleur, $\partial_t T$ est d'ordre $\Delta T/t_\mathrm{diff}$ et le laplacien d'ordre $\Delta T/(d/2)^2$. Il vient

$$t_\mathrm{diff}\sim \frac{(d/2)^2}{D_\mathrm{th}}$$

À températures fixées, la durée nécessaire pour atteindre la température voulue est proportionnelle à cette échelle. Ainsi,

$$V_0\sim \frac{4LD_\mathrm{th}}{d^2}$$

$$\boxed{m=-2}$$

### Q12

#### Solution

Le rapport du temps de diffusion de Q11 et de la constante de temps de Q9 est, en ordre de grandeur,

$$\frac{t_\mathrm{diff}}{\tau}\sim\frac{\alpha d}{\lambda_\mathrm{Fe}}$$

Le quotient est proportionnel au nombre de Biot, que l'on peut définir avec la longueur caractéristique $d/4$ égale au rapport du volume à la surface d'échange.

- Si $\boxed{\alpha d\ll\lambda_\mathrm{Fe}}$, la diffusion interne est rapide devant l'apport de chaleur à travers la surface. Le modèle isotherme de Q9 est adapté.
- Si $\boxed{\alpha d\gg\lambda_\mathrm{Fe}}$, la résistance à l'échange en surface est faible devant celle à la conduction dans le métal. Le modèle de Q11 convient.

Lorsque les deux échelles sont comparables, il faut résoudre la diffusion interne avec la condition d'échange convectif en surface.

### I.2°) b) Traitement anticorrosion

### Q13

#### Solution

Une couche continue isole le fer du milieu corrosif. En présence d'un électrolyte, le zinc, dont le potentiel standard d'oxydoréduction est le plus bas, s'oxyde préférentiellement. Si une rayure expose le fer, le zinc en contact électrique avec lui joue le rôle d'**anode sacrificielle**, et le fer est maintenu cathodique. Le revêtement protège donc encore le fer au voisinage d'un petit défaut.

Le zinc se consomme, ce qui limite la durée de la protection. Le revêtement doit être suffisamment épais et adhérent, uniformément appliqué sur une surface propre et rester en contact électrique avec le fer. Un défaut étendu par rapport à la surface de zinc disponible accélère l'épuisement local du zinc.

### Q14

#### Solution

Le générateur impose le courant suivant dans le circuit extérieur et dans la cuve.

```text
Borne + du générateur → Anode en zinc → Électrolyte → Cathode en fer → Borne −
```

Le courant conventionnel se referme dans le générateur de la borne négative vers la borne positive. La cathode est le ressort relié à la borne négative. Les ions zinc s'y réduisent.

$$\boxed{\mathrm{Zn}^{2+}_{\mathrm{(aq)}}+2e^-\longrightarrow\mathrm{Zn}_{\mathrm{(s)}}}$$

L'anode de zinc est reliée à la borne positive. Le métal y est oxydé, ce qui alimente le bain en ions zinc.

$$\boxed{\mathrm{Zn}_{\mathrm{(s)}}\longrightarrow\mathrm{Zn}^{2+}_{\mathrm{(aq)}}+2e^-}$$

### Q15

#### Solution

On note $\delta$ l'épaisseur du dépôt, égale à $10\,\mu\mathrm{m}$. Avec une section de fil $S=5\,\mathrm{mm^2}$, son diamètre est

$$d=\sqrt{\frac{4S}{\pi}}$$

Comme les spires sont peu inclinées, la longueur développée est voisine de $\pi DN$. En négligeant les extrémités, on obtient

$$S_\mathrm{ext}\simeq\pi^2dDN$$

$$S_\mathrm{ext}\simeq 5{,}0\times10^{-2}\,\mathrm{m^2}$$

Puisque $\delta\ll d$, la masse de zinc déposée vaut approximativement $\rho_\mathrm{Zn}S_\mathrm{ext}\delta$. Chaque atome de zinc déposé consomme deux électrons. Si tout le courant sert au dépôt, le temps est minimal.

$$t_\mathrm{min}=\frac{2N_\mathrm A e\,\rho_\mathrm{Zn}S_\mathrm{ext}\delta}{M_\mathrm{Zn}I}$$

$$t_\mathrm{min}\simeq 1{,}0\times10^4\,\mathrm s$$

$$\boxed{t_\mathrm{min}\simeq 2{,}9\,\mathrm h}$$

Sur la figure 6 du sujet, on lit à $+1\,\mathrm A$ sur la branche anodique du zinc et à $-1\,\mathrm A$ sur la branche cathodique du dépôt sur le fer

$$E_\mathrm a\simeq-0{,}30\,\mathrm V$$

$$E_\mathrm c\simeq-1{,}60\,\mathrm V$$

L'écart entre ces potentiels d'électrode est d'environ $1{,}3\,\mathrm V$. La tension mesurée entre les bornes métalliques comprend aussi la chute ohmique dans la cuve.

$$U=E_\mathrm a-E_\mathrm c+R_0I$$

$$\boxed{U\simeq6{,}3\,\mathrm V}$$

Dans le modèle de dépôt intégral à courant et tension constants, l'énergie électrique vaut

$$W_\text{élec}=UI t_\mathrm{min}$$

$$\boxed{W_\text{élec}\simeq 6{,}6\times10^4\,\mathrm J}$$

### Q16

#### Solution

À pH 5, on peut écrire la demi-réaction de dégagement du dihydrogène sous la forme

$$2\,\mathrm{H_3O^+}+2e^-\longrightarrow\mathrm{H_2}+2\,\mathrm{H_2O}$$

Avec la convention usuelle $p_{\mathrm H_2}=1\,\mathrm{bar}$, le potentiel d'équilibre donné par la relation de Nernst vaut, à $298\,\mathrm K$,

$$E_{\mathrm{eq},\mathrm H_2}=-0{,}059\,\mathrm V\times\mathrm{pH}$$

À $\mathrm{pH}=5$, il vaut environ $-0{,}30\,\mathrm V$. La surtension cathodique donnée décale le début du dégagement sur le fer.

$$E_\mathrm{seuil}=E_{\mathrm{eq},\mathrm H_2}+\eta_\mathrm c$$

$$E_\mathrm{seuil}\simeq-0{,}95\,\mathrm V$$

Le potentiel cathodique obtenu en supposant un courant intégralement consacré au dépôt est voisin de $-1{,}60\,\mathrm V$, donc inférieur à ce seuil. **Le dégagement de dihydrogène peut concurrencer le dépôt de zinc.** Le courant imposé se partage alors entre le dépôt et la production de dihydrogène. Le rendement en zinc est inférieur à l'unité et la durée de Q15 est une borne inférieure. La courbe de dégagement du dihydrogène serait nécessaire pour chiffrer le partage du courant sur le fer. À mesure que le fer se recouvre, il faudrait aussi connaître la cinétique sur le zinc.

## Partie II — Propagation d’ondes d’élongation dans un ressort

### II.1°) Équation de propagation

### Q17

#### Solution

Sous une force axiale $F$, les deux ressorts montés en série portent le même effort. Leurs allongements s’additionnent.

$$\frac{F}{k_{\mathrm{eq}}}=\frac{2F}{k}$$

$$\boxed{k_{\mathrm{eq}}=\frac{k}{2}}$$

Les longueurs à vide s’additionnent également.

$$\boxed{\ell_{\mathrm{eq}}=2\ell_0}$$

Avec $n$ ressorts identiques en série, la raideur est divisée par $n$ et la longueur à vide est multipliée par $n$. Le produit $\alpha=k\ell_0$ est donc indépendant de la longueur pour des ressorts de même constitution. Dans le modèle continu d’un ressort uniforme, un tronçon de longueur à vide $\ell$ a pour raideur

$$\boxed{k(\ell)=\frac{\alpha}{\ell}}$$

La formule de Q7 est compatible avec ce résultat puisque $\ell_0=Np$. Elle donne

$$\boxed{\alpha=\frac{Gd^4p}{8D^3}}$$

### Q18

#### Solution

Le tronçon repéré par $x$ et $x+\mathrm dx$ occupe l’intervalle dont les extrémités sont $x+\xi(x,t)$ et $x+\mathrm dx+\xi(x+\mathrm dx,t)$. Son allongement vaut

$$\delta\ell=\xi(x+\mathrm dx,t)-\xi(x,t)$$

Au premier ordre en $\mathrm dx$, on a

$$\delta\ell\simeq \partial_x\xi(x,t)\,\mathrm dx$$

La raideur du tronçon est $\alpha/\mathrm dx$. En traction, ses voisins le tirent vers la gauche en $x$ et vers la droite en $x+\mathrm dx$. L’effort axial de la partie située avant $x$ sur celle située après $x$ est donc

$$\boxed{F(x,t)=-\alpha\,\partial_x\xi(x,t)}$$

Par action et réaction, l’effort de la partie située après $x+\mathrm dx$ sur le tronçon vaut $-F(x+\mathrm dx,t)$.

### Q19

#### Solution

La tranche a pour masse $\mu\,\mathrm dx$, où $\mu=m_{\mathrm{ressort}}/\ell_0$. En négligeant le poids, la deuxième loi de Newton en projection axiale donne

$$\mu\,\mathrm dx\,\partial_t^2\xi(x,t)=F(x,t)-F(x+\mathrm dx,t)$$

Au premier ordre en $\mathrm dx$, le membre de droite vaut $-\partial_xF(x,t)\,\mathrm dx$. Avec la loi de Q18, on obtient l’équation de d’Alembert.

$$\boxed{\partial_x^2\xi-\frac{1}{c^2}\partial_t^2\xi=0}$$

$$\boxed{c=\sqrt{\frac{\alpha}{\mu}}}$$

### II.2°) Modélisation des pertes

### Q20

#### Solution

L’action extérieure impose le déplacement $\xi(t)=\xi_0\cos(\omega t)$. La puissance reçue de la force visqueuse par la masse est négative.

$$\mathcal P_f=-\eta\dot{\xi}^{\,2}$$

Sur la période $T=2\pi/\omega$, l’énergie dissipée est l’opposé du travail de cette force.

$$E_f=\eta\omega^2\xi_0^2\int_0^T\sin^2(\omega t)\,\mathrm dt$$

Comme l’intégrale vaut $T/2$, on obtient

$$\boxed{E_f=\pi\eta\omega\,\xi_0^2}$$

### Q21

#### Solution

On représente $F=k\xi+\eta\dot{\xi}$ en fonction de $\xi$. À $t=0$, le point représentatif est à l’extrême droite de l’ellipse, à l’abscisse $\xi_0$ et à l’ordonnée $k\xi_0$. Comme $\dot{\xi}(0)=0$, sa vitesse est alors verticale. La dérivée de l’ordonnée est

$$\dot F(0)=-\eta\omega^2\xi_0$$

Elle est négative pour $\eta>0$ et $\xi_0>0$. **L’ellipse de la figure 7 est parcourue dans le sens horaire.**

### Q22

#### Solution

Sur une période, la variation de l’énergie élastique est nulle. La circulation de $F$ s’écrit

$$\oint F\,\mathrm d\xi=\int_0^T\bigl(k\xi\dot{\xi}+\eta\dot{\xi}^{\,2}\bigr)\,\mathrm dt$$

Le premier terme est la dérivée temporelle de $k\xi^2/2$. L’intégrale se réduit donc à $E_f$. La branche haute $F_+(\xi)$ correspond à $\dot{\xi}>0$, la branche basse $F_-(\xi)$ à $\dot{\xi}<0$. Par conséquent,

$$\oint F\,\mathrm d\xi=\int_{-\xi_0}^{\xi_0}\bigl(F_+(\xi)-F_-(\xi)\bigr)\,\mathrm d\xi$$

**Cette intégrale est l’aire de la boucle et vaut $E_f$.**

### Q23

#### Solution

Pour une excitation de pulsation $\omega>0$, le frottement visqueux équivalent doit vérifier

$$\pi\eta_{\mathrm{eq}}\omega\xi_0^2=\pi\beta\xi_0^2$$

On en déduit

$$\boxed{\eta_{\mathrm{eq}}=\frac{\beta}{\omega}}$$

### Q24

#### Solution

Sous une force excitatrice $F_{\mathrm{ext}}$, la masse suit l’équation

$$m\ddot{\xi}+\eta_{\mathrm{eq}}\dot{\xi}+k\xi=F_{\mathrm{ext}}(t)$$

Avec la convention $e^{i\omega t}$, la dérivation temporelle se traduit par une multiplication par $i\omega$. L’équation sur les amplitudes est donc

$$\bigl(-m\omega^2+k+i\omega\eta_{\mathrm{eq}}\bigr)\widehat{\xi}=\widehat F_{\mathrm{ext}}$$

Le coefficient de $\widehat{\xi}$ hors inertie est la raideur complexe.

$$\boxed{\underline{k}=k+i\beta}$$

### Q25

#### Solution

Avec $\alpha=\alpha_r+i\alpha_i$, l’équation s’écrit $\mu\partial_t^2\xi=\alpha\partial_x^2\xi$. Le facteur $e^{i(\omega t-Kx)}$ est multiplié par $-\omega^2$ en le dérivant deux fois par rapport au temps, et par $-K^2$ en le dérivant deux fois par rapport à $x$. Il vient

$$\boxed{K^2=\frac{\mu\omega^2}{\alpha_r+i\alpha_i}}$$

À fréquence positive, la branche progressive vers les $x$ croissants est celle dont la partie réelle est positive.

### Q26

#### Solution

La phase $\omega t-\operatorname{Re}(K)x$ se déplace à la vitesse

$$\boxed{v_\varphi=\frac{\omega}{\operatorname{Re}(K)}}$$

Pour la branche progressive, $\operatorname{Re}(K)/\omega$ est la partie réelle de $\sqrt{\mu/(\alpha_r+i\alpha_i)}$. Cette grandeur est indépendante de $\omega$. **Le milieu est non dispersif dans ce modèle.** En posant $c_r=\sqrt{\alpha_r/\mu}$, on a, au premier ordre en $\alpha_i/\alpha_r$,

$$v_\varphi\simeq c_r$$

Les composantes de Fourier d’une onde réelle subissent le même retard par unité de longueur. Leurs amplitudes peuvent évoluer différemment, comme en Q27 et Q28.

### Q27

#### Solution

Pour $\alpha_i>0$ et $\alpha_i/\alpha_r\ll1$, la branche progressive de Q25 donne

$$K\simeq\frac{\omega}{c_r}\left(1-i\frac{\alpha_i}{2\alpha_r}\right)$$

Le module du facteur $e^{i(\omega t-Kx)}$ vaut $e^{\operatorname{Im}(K)x}$. La partie imaginaire de $K$ est négative, d’où une décroissance de l’amplitude en $e^{-x/\delta}$, avec la longueur d’atténuation

$$\boxed{\delta=-\frac{1}{\operatorname{Im}(K)}}$$

$$\delta\simeq\frac{2\alpha_r c_r}{\omega\alpha_i}$$

**Les composantes de fréquence élevée sont atténuées sur une distance plus courte.**

### Q28

#### Solution

Le créneau est de moyenne nulle et change de signe par translation de $T_0/2$. Avec $\omega_0=2\pi/T_0$ et l’origine temporelle au début du palier positif, sa série de Fourier s’écrit

$$\xi(0,t)=\frac{4\xi_0}{\pi}\sum_{j=0}^{\infty}\frac{\sin\bigl((2j+1)\omega_0t\bigr)}{2j+1}$$

Pour l’onde progressive et en l’absence de réflexion, l’harmonique de rang $2j+1$ est multipliée par $e^{-(2j+1)x/\delta_0}$, où $\delta_0=\delta(\omega_0)$. Toutes les composantes présentent le même retard $x/v_\varphi$. À distance assez grande pour que les termes d’ordre supérieur soient négligeables devant le fondamental, il reste

$$\boxed{\xi(x,t)\simeq\frac{4\xi_0}{\pi}e^{-x/\delta_0}\sin\!\left(\omega_0\left(t-\frac{x}{v_\varphi}\right)\right)}$$

**Le signal prend donc une forme quasi sinusoïdale de période $T_0$, avec une amplitude atténuée.**

### II.3°) Deux applications

### II.3°) a) Validation de la modélisation usuelle pour un ressort de raideur k

### Q29

#### Solution

On prend $\omega>0$ et $K>0$. La phase du premier terme reste constante lorsque $x$ croît à la vitesse $\omega/K$. Il s’agit donc d’une onde qui se propage vers les abscisses croissantes. La phase du second terme se déplace à la même vitesse en sens inverse.

Dans l'équation d'onde, dériver deux fois en $x$ multiplie chacun des termes par $-K^2$. Dériver deux fois en $t$ multiplie chacun par $-\omega^2$. On en déduit

$$\boxed{\omega=cK}$$

### Q30

#### Solution

En notant $\xi$ le déplacement longitudinal, l'extrémité fixe impose

$$\xi(0,t)=0$$

À droite, la masse subit la force axiale exercée par le ressort. La deuxième loi de Newton donne

$$m\partial_t^2\xi(\ell_0,t)=-\alpha\partial_x\xi(\ell_0,t)$$

La première condition impose $A+B=0$ dans l'écriture de la Q29. L'amplitude spatiale complexe s'écrit alors $C\sin(Kx)$ pour une constante $C$ non nulle. La condition sur la masse donne

$$m\omega^2\sin(K\ell_0)=\alpha K\cos(K\ell_0)$$

Pour une pulsation non nulle, $\cos(K\ell_0)$ ne peut s'annuler dans cette relation. En remplaçant $K$ par $\omega/c$, il vient

$$\boxed{\tan\!\left(\sqrt{\frac{\mu}{\alpha}}\,\omega\ell_0\right)=\frac{\sqrt{\mu\alpha}}{m\omega}}$$

### Q31

#### Solution

Posons $u=\omega\ell_0/c$ et $r=\mu\ell_0/m>0$. L’équation de Q30 devient

$$\tan u=\frac{r}{u}$$

On trace les deux membres en fonction de $u>0$.

Sur chaque intervalle $]n\pi,n\pi+\pi/2[$, avec $n$ entier naturel, la tangente croît de zéro jusqu'à $+\infty$. La courbe $r/u$ est positive et décroissante. Au bord gauche, elle est au-dessus de la tangente, y compris pour $n=0$ où elle tend vers $+\infty$. Au bord droit, elle est sous la tangente. Il existe donc exactement une intersection dans chacun de ces intervalles. Sur les autres demi-branches de la tangente, celle-ci est négative. **Le système possède ainsi une infinité de pulsations propres positives.**

### Q32

#### Solution

Dans la limite $\mu\ell_0/m\ll1$, la première racine de $u\tan u=r$ est proche de zéro. À l'ordre dominant, $u\tan u\simeq u^2$. En revenant à $\omega$, on trouve

$$\frac{\omega^2\ell_0^2}{c^2}\simeq\frac{\mu\ell_0}{m}$$

Comme $c^2=\alpha/\mu$ et $\alpha=k\ell_0$, on retrouve pour le mode fondamental la pulsation usuelle

$$\boxed{\omega\simeq\omega_0}$$

$$\boxed{\omega_0=\sqrt{\frac{k}{m}}}$$

### Q33

#### Solution

La condition $\omega_0\ell_0/c\ll1$ s'écrit comme une condition sur la longueur ou le temps de propagation.

$$\boxed{\ell_0\ll\frac{c}{\omega_0}}$$

Or, avec les expressions de $c$ et $\omega_0$,

$$\left(\frac{\omega_0\ell_0}{c}\right)^2=\frac{\mu\ell_0}{m}$$

Si $M=\mu\ell_0$ désigne la masse du ressort, la condition équivalente est

$$\boxed{M\ll m}$$

L'inertie du ressort est alors négligeable à l'échelle du mouvement de la masse. Pendant le temps de traversée $\ell_0/c$, sa déformation évolue peu et on peut utiliser une loi de raideur quasi statique pour le mode fondamental.

### II.3°) b) Décollage d’un ressort vertical comprimé

### Q34

#### Solution

Sur la tranche, la partie du ressort située en dessous exerce $F(x,t)$ dans la convention de Q18. La partie au-dessus exerce $-F(x+\mathrm{d}x,t)$. Le poids projeté sur l'axe ascendant vaut $-\mu g\,\mathrm{d}x$. La dynamique s'écrit

$$\mu\,\mathrm{d}x\,\partial_t^2\xi(x,t)=F(x,t)-F(x+\mathrm{d}x,t)-\mu g\,\mathrm{d}x$$

Au premier ordre en $\mathrm{d}x$, en substituant $F=-\alpha\partial_x\xi$, on obtient

$$\boxed{\mu\partial_t^2\xi=\alpha\partial_x^2\xi-\mu g}$$

### Q35

#### Solution

À l'équilibre, la Q34 donne

$$\xi_{\mathrm{eq}}''(x)=\frac{\mu g}{\alpha}$$

Le bas est immobile sur le sol, avec $\xi_{\mathrm{eq}}(0)=0$. Le haut est libre, avec $\xi_{\mathrm{eq}}'(\ell_0)=0$. Les deux intégrations donnent

$$\boxed{\xi_{\mathrm{eq}}(x)=\frac{\mu g}{\alpha}\left(\frac{x^2}{2}-\ell_0x\right)}$$

L'allongement total signé est donc

$$\Delta\ell_{\mathrm{eq}}=-\frac{\mu g\ell_0^2}{2\alpha}$$

$$\boxed{\Delta\ell_{\mathrm{eq}}=-\frac{Mg}{2k}}$$

**Le ressort se raccourcit sous son propre poids.** Le raccourcissement est celui que provoquerait une charge égale à la moitié du poids total appliquée au sommet d'un ressort sans masse de même raideur. L'effort de compression décroît linéairement du sol au sommet.

### Q36

#### Solution

Le profil $\xi_{\mathrm{eq}}$ est indépendant du temps et vérifie $\alpha\xi_{\mathrm{eq}}''=\mu g$. En soustrayant son équation de celle de $\xi$, le terme de pesanteur s'élimine. On retrouve l'équation homogène de la Q19.

$$\boxed{\partial_t^2\varepsilon=c^2\partial_x^2\varepsilon}$$

### Q37

#### Solution

Avant le lâcher, la compression est maintenue. L'accélération est nulle et, d'après Q36, $\partial_x^2\varepsilon=0$. Le profil est affine. Il vaut zéro en $x=0$ et $-a$ en $x=\ell_0$, où $a>0$ désigne la compression supplémentaire.

$$\boxed{\varepsilon(x,t)=-\frac{a}{\ell_0}x}$$

Ce profil donne le déplacement initial. La vitesse longitudinale initiale est nulle.

### Q38

#### Solution

Le profil vérifie l'équation suivante.

$$f''+\frac{\omega^2}{c^2}f=0$$

Pour $\omega>0$, c'est une combinaison d'un cosinus et d'un sinus de nombre d'onde $\omega/c$.

Le bas reste immobile pendant le contact, d'où $f(0)=0$. Au sommet libre, $\partial_x\xi(\ell_0,t)=0$. Comme $\xi_{\mathrm{eq}}'(\ell_0)=0$, il vient $f'(\ell_0)=0$.

Il reste donc $f(x)=C\sin(\omega x/c)$ et, pour $C\ne0$, on doit avoir $\cos(\omega\ell_0/c)=0$. La solution affine associée à $\omega=0$ est nulle sous les deux conditions aux limites.

Pour les entiers $n\ge0$, les pulsations et les modes de vitesse initiale nulle sont

$$\boxed{\omega_n=\frac{(2n+1)\pi c}{2\ell_0}}$$

$$\boxed{\varepsilon_n(x,t)=C_n\sin\!\left(\frac{\omega_n x}{c}\right)\cos(\omega_n t)}$$

### Q39

#### Solution

On prolonge le profil initial en une fonction $\varphi$ impaire par rapport à $0$ et paire par rapport à $\ell_0$. Ces deux symétries donnent $\varphi(x+2\ell_0)=-\varphi(x)$. La fonction est donc $4\ell_0$-périodique, continue et affine par morceaux. Sa décomposition de Fourier ne comporte que les sinus d'indice impair, précisément ceux de la Q38. En posant $K_n=\omega_n/c$, leur coefficient s'obtient par projection du profil initial.

$$b_n=\frac{2}{\ell_0}\int_0^{\ell_0}\left(-\frac{ax}{\ell_0}\right)\sin(K_n x)\,\mathrm{d}x$$

$$b_n=-\frac{2a(-1)^n}{\ell_0^2K_n^2}$$

La superposition cherchée, valable tant que le contact subsiste, est donc

$$\boxed{\varepsilon(x,t)=\sum_{n=0}^{\infty}b_n\sin(K_n x)\cos(\omega_n t)}$$

Le profil des déplacements converge uniformément puisque les amplitudes décroissent en $1/(2n+1)^2$. La vitesse initiale est nulle à l'intérieur du ressort, où le profil prolongé est localement affine. Le sommet, dont la pente passe de la valeur imposée par la compression à celle d'une extrémité libre, lance un front de décompression au moment du lâcher.

### Q40

#### Solution

Le sol exerce une réaction verticale $R$ dirigée vers le haut. Sur une tranche accolée au sol, l'effort du ressort au bord supérieur est l'opposé de $F$ défini en Q18. Lorsque l'épaisseur tend vers zéro, l'inertie et le poids de la tranche tendent vers zéro. Il reste

$$R(t)=-\alpha\partial_x\xi(0,t)$$

En utilisant la pente statique trouvée en Q35,

$$\boxed{R(t)=Mg-\alpha\partial_x\varepsilon(0,t)}$$

Le contact peut subsister seulement si $R\ge0$. Pour une réaction continue qui s'annule au décollage, la condition est donc

$$\boxed{\partial_x\varepsilon(0,t_d)=\frac{\mu g\ell_0}{\alpha}}$$

Le signe moins imprimé dans l'énoncé donnerait une réaction égale à deux fois le poids.

Pour évaluer le seuil dans le modèle du lâcher instantané, on utilise le prolongement $\varphi$ de la Q39. Tant que le sol impose un déplacement nul, la solution peut s'écrire

$$\varepsilon(x,t)=\frac{\varphi(x-ct)+\varphi(x+ct)}{2}$$

L'imparité de $\varphi$ entraîne $\partial_x\varepsilon(0,t)=\varphi'(ct)$ aux instants où la pente existe.

Sur $]0,\ell_0[$, cette pente vaut $-a/\ell_0$. Par réflexion paire, elle vaut $+a/\ell_0$ sur $]\ell_0,3\ell_0[$. Le prolongement ne comporte que ces deux pentes.

La réaction sous l'hypothèse de contact saute donc de $Mg+ka$ à $Mg-ka$ à l'arrivée du front, à $t=\ell_0/c$. Le minimum de la réaction ainsi prolongée est $Mg-ka$. Le seuil est

$$\boxed{a_{\min}=\frac{Mg}{k}}$$

Pour $a>a_{\min}$, le sol ne peut fournir la réaction négative qu'exigerait la poursuite du contact. Le ressort décolle dès $t_d=\ell_0/c$. À l'égalité, la réaction peut devenir nulle sans séparation, ce qui constitue le cas marginal.

## Bilan

La torsion du fil donne la raideur du ressort hélicoïdal. Les temps caractéristiques d’échange et de diffusion fixent le régime de chauffe, et le dépôt de zinc dépend de la charge effectivement consacrée à la réduction. Pour les ondes, les pertes atténuent davantage les hautes fréquences. La masse du ressort peut être négligée pour le mode fondamental si elle est petite devant la charge. Elle joue un rôle déterminant dans le décollage, qui survient lorsque le mouvement avec contact exigerait une traction du sol.
