# Centrale-Supélec PSI — Physique-chimie 2 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.2 Astra Max · vitesse non renseignée

## Présentation du sujet

L'épreuve dure 4 heures, calculatrice autorisée. Les 39 questions portent sur trois dispositifs : un transformateur miniaturisé à enroulements de cuivre, un transformateur piézoélectrique et un magnétomètre à saturation périodique. On distingue dans chaque cas la loi du matériau et la grandeur effectivement mesurée aux bornes du dispositif.

Certaines figures de l'extrait ne conservent que leurs légendes ou leurs graduations. Les résultats qui nécessitent une lecture manquante sont donnés en fonction de cette lecture, sans lui attribuer de valeur fictive.

## Partie I — Le transformateur miniaturisé

**I.A – Les enroulements**

### Q1
#### Solution

La densité de courant a pour norme $I/S$. La loi d'Ohm locale donne $E=I/(\gamma S)$ et la chute de tension sur la longueur $L$ vaut $EL$. Ainsi,

$$\boxed{R=\frac{L}{\gamma S}}$$

### Q2
#### Solution

Il faut suivre la **ligne médiane du cuivre** de $A$ à $B$. Pour une piste de largeur $10\,\mu\mathrm m$ et d'épaisseur $3\,\mu\mathrm m$, sa section est $S=3{,}0\times10^{-11}\,\mathrm{m^2}$. Si $L_{AB}$ est la somme des longueurs des segments médians,

$$\boxed{R_e=5{,}65\times10^{-4}\,\frac{L_{AB}}{1\,\mu\mathrm m}\ \Omega}$$

L'échelle est celle de **quelques dixièmes d'ohm** : à titre d'estimation, si la cote $25\,\mu\mathrm m$ représente le pas de la spirale, l'aire d'emprise divisée par le pas donne $L_{AB}\sim(100\,\mu\mathrm m)^2/(25\,\mu\mathrm m)$, soit environ $400\,\mu\mathrm m$ et $R_e\sim0{,}2\,\Omega$. Le tracé des segments n'est pas conservé pour affiner cette estimation.

La résistance provoque des **pertes Joule** $R_e I_{\mathrm{eff}}^2$, donc un échauffement et une baisse du rendement, et une **chute de tension en charge**.

### Q3
#### Solution

En fonctionnement linéaire avec contre-réaction, l'entrée inverseuse est à la masse virtuelle. Le courant qui traverse $Z$ traverse ensuite $R_{\mathrm{ref}}$, car le courant d'entrée de l'ALI est nul. La loi des nœuds donne

$$\boxed{\underline U_s=-\frac{R_{\mathrm{ref}}}{\underline Z}\,\underline U_e}$$

### Q4
#### Solution

Notons $a_e,a_s$ les amplitudes en carreaux, $p$ la période en carreaux et $\delta=\arg\underline U_s-\arg\underline U_e$. Pour des maxima homologues aux instants $t_s,t_e$, on a $\delta=2\pi(t_e-t_s)/T$ modulo $2\pi$. Les calibres de la figure 3a donnent

$$\begin{aligned}
T&=p\times200\,\mathrm{ns},\\
|\underline Z|&=R_{\mathrm{ref}}\frac{a_e\times2\,\mathrm{mV}}{a_s\times2\,\mathrm V}
=\frac{a_e}{a_s}\,\Omega .
\end{aligned}$$

Puisque $\underline Z=-|\underline Z|e^{-j\delta}$, l'identification à $R_e+j\omega L$ donne

$$\begin{aligned}
Z_r&=-|\underline Z|\cos\delta,\\
Z_i&=|\underline Z|\sin\delta,\\
\boxed{R_e}&=Z_r,\\
\boxed{L}&=\frac{T Z_i}{2\pi}.
\end{aligned}$$

Les traces de la figure 3a manquent : les calibres seuls ne fixent ni le module, ni la phase, ni la période.

### Q5
#### Solution

Une entrée plus grande améliore la mesure vis-à-vis du bruit et de l'incertitude de lecture, à condition de rester en régime linéaire. À $30\,\mathrm{mV}$, l'amplitude demandée en sortie est

$$U_{s,\mathrm{dem}}=\frac{30}{|\underline Z|/(1\,\Omega)}\,\mathrm V.$$

Pour $|\underline Z|<2\,\Omega$, elle dépasse $15\,\mathrm V$ : on prévoit une **sinusoïde déformée, écrêtée aux alimentations**. La condition pour éviter cet écrêtage est $R_{\mathrm{ref}}U_0/|\underline Z|<15\,\mathrm V$. **Diminuer $R_{\mathrm{ref}}$ réduit l'excursion de sortie nécessaire**, sans diminuer la tension appliquée à l'entrée du montage.

### Q6
#### Solution

Avec $R'_{\mathrm{ref}}=100{,}00\,\Omega$, la prédiction linéaire devient

$$\begin{aligned}
U_{s,\mathrm{dem}}&=\frac{3}{|\underline Z|/(1\,\Omega)}\,\mathrm V,\\
I_{s,\mathrm{dem}}&=\frac{30}{|\underline Z|/(1\,\Omega)}\,\mathrm{mA}
\end{aligned}$$

en amplitudes. La tension demandée a été divisée par dix, **pas le courant**.

Un plateau bien en deçà de $15\,\mathrm V$ est à tester comme une **limitation en courant de sortie** : un plateau à $b$ carreaux du zéro correspond approximativement à $I_{\mathrm{lim}}=b\times1\,\mathrm V/R'_{\mathrm{ref}}$, soit **$10b\,\mathrm{mA}$**, si la tension du nœud inverseur est négligeable devant celle du plateau. Une déformation en rampes de pente constante se testerait autrement : $b$ carreaux verticaux en $q$ carreaux horizontaux donnent une vitesse de balayage de $5b/q\,\mathrm{V/\mu s}$, à comparer à $\omega U_{s,\mathrm{dem}}$. Les courbes de la figure 3b ne sont pas visibles pour identifier et chiffrer la limitation observée.

### Q7
#### Solution

On découpe les conducteurs en portions en regard. Pour une aire commune $A_j$ et un écart isolant $g_j$, l'approximation plane, sans effets de bord, donne

$$\boxed{C_p\simeq\varepsilon_0\varepsilon_r\sum_j\frac{A_j}{g_j}}$$

Pour des pistes voisines dans le plan du circuit, les armatures sont les **flancs** : $A_j=e_{\mathrm{Cu}}\ell_j$, où $\ell_j$ est la longueur de vis-à-vis. Avec $e_{\mathrm{Cu}}=3\,\mu\mathrm m$,

$$C_p\simeq(1{,}33\,\mathrm{pF})\sum_j\frac{\ell_j}{g_j}.$$

Il faut compter chaque vis-à-vis une fois et mesurer l'écart **bord à bord**, non le pas d'un enroulement. Le détail de la figure 4a manque pour évaluer cette somme. La permittivité relative $5\times10^4$ est **exceptionnellement grande** devant celle de l'air, voisine de 1, ou des isolants courants, souvent de l'ordre de quelques unités.

### Q8
#### Solution

Prenons $i$ de $A_1$ vers $A_2$, $i_1$ entrant dans le montage et les tensions par rapport au retour commun du modèle. Comme $u_2=mu_1$,

$$\boxed{i=C_p(1-m)\frac{\mathrm du_1}{\mathrm dt}}$$

À sortie ouverte, le courant entrant dans l'enroulement secondaire est $i$. Le courant entrant dans l'enroulement primaire idéal vaut donc $-mi$, les puissances instantanées des deux enroulements se compensant. Le courant total d'entrée est $i_1=i-mi$, soit

$$\boxed{i_1=C_p(1-m)^2\frac{\mathrm du_1}{\mathrm dt}}$$

Sans capacité parasite, **$i_1=0$ à vide** pour le transformateur idéal.

### Q9
#### Solution

Pour le front de $9\,\mathrm V$ sur $1{,}05-1{,}00=0{,}05\,\mu\mathrm s$, la pente en valeur absolue est $1{,}8\times10^8\,\mathrm{V\,s^{-1}}$. Avec $m=0{,}9$,

$$\boxed{|i_1|_{\max}=1{,}8\,\mu\mathrm A\,\frac{C_p}{1\,\mathrm{pF}}}$$

La valeur en ampères dépend de la lecture géométrique de Q7. Ce sont des **pointes de courant à vide**, opposées sur les fronts montant et descendant. Elles sollicitent la source, engendrent des pertes dans les résistances et favorisent les perturbations électriques. À excursion de tension fixée, leur amplitude croît comme l'inverse de la durée du front.

**I.B – Le matériau magnétique**

### Q10
#### Solution

Pour une orbite circulaire de rayon $r$ parcourue à la vitesse $v$, l'intensité équivalente en valeur absolue est $e v/(2\pi r)$. Le moment magnétique a pour norme cette intensité multipliée par $\pi r^2$. Avec $\sigma_e=m_e r v=\hbar$,

$$\boxed{\mu_e=\frac{e\hbar}{2m_e}\simeq9{,}4\times10^{-24}\,\mathrm{A\,m^2}}$$

Le moment magnétique est opposé au moment cinétique, car l'électron porte la charge $-e$.

### Q11
#### Solution

Le nombre d'atomes par unité de volume est $\rho\mathcal N_a/M$. À saturation, tous les moments s'ajoutent dans la même direction :

$$\boxed{M_{\mathrm{sat}}=\frac{\rho\mathcal N_a}{M}\,z\mu_e}$$

Avec $M_{\mathrm{Fe}}=55{,}8\times10^{-3}\,\mathrm{kg\,mol^{-1}}$ et $z=4$, on trouve **$M_{\mathrm{sat}}(\mathrm{Fe})\simeq3{,}2\times10^6\,\mathrm{A\,m^{-1}}$** dans ce modèle.

### Q12
#### Solution

Posons $a=150\,\mu\mathrm m$. Le moment du cube et le courant de la boucle équivalente sont

$$\begin{aligned}
m_a&=M_{\mathrm{sat}}a^3\simeq1{,}1\times10^{-5}\,\mathrm{A\,m^2},\\
I&=\frac{m_a}{\pi a^2/4}\simeq6{,}1\times10^2\,\mathrm A .
\end{aligned}$$

**Une seule spire microscopique devrait porter plusieurs centaines d'ampères** pour produire le moment des atomes alignés du cube.

### Q13
#### Solution

Le champ d'excitation sur un cercle intérieur au tore varie comme $1/r$. Sa norme varie peu sur la section si **l'épaisseur radiale du tore est petite devant le rayon moyen** $\ell_t/(2\pi)$. Il en est alors de même de la norme de $B$ dans le matériau homogène.

### Q14
#### Solution

Pour le bobinage torique idéalisé, tout plan méridien est un plan de symétrie de la distribution des courants. Le champ magnétique, vecteur axial, est perpendiculaire à ce plan aux points de ce plan. La direction est donc azimutale. L'invariance par rotation rend les composantes indépendantes de $\theta$. Le milieu étant isotrope,

$$\begin{aligned}
\vec H&=H\vec e_\theta,\\
\vec B&=B\vec e_\theta .
\end{aligned}$$

### Q15
#### Solution

On oriente le cercle moyen dans le sens associé au courant $i>0$ par la règle de la main droite. La circulation de $\vec H$ vaut $N_t i$ par le théorème d'Ampère. Dans l'approximation de Q13,

$$\boxed{H=\frac{N_t i}{\ell_t}}$$

$$\boxed{B=\mu_0\mu_r\frac{N_t i}{\ell_t}}$$

### Q16
#### Solution

Le flux totalisé par les spires est $\lambda=N_t S_t B$. En convention récepteur, $u=\mathrm d\lambda/\mathrm dt$. Posons $L_0=\mu_0N_t^2S_t/\ell_t$. L'impédance vaut

$$\boxed{\underline Z=j\omega L_0\mu_r}$$

Pour $\mu_r$ réel et en négligeant la résistance du fil, l'impédance est imaginaire pure : **pas de dissipation moyenne**.

### Q17
#### Solution

Avec $\underline\mu_r=\mu'_r-j\mu''_r$, la partie réelle de $\underline Z$ est $\omega L_0\mu''_r$. D'où

$$\boxed{P_c=\omega\mu_0\mu''_r\frac{N_t^2S_t}{\ell_t}\,I_{\mathrm{eff}}^2}$$

Elle est positive avec la convention temporelle $e^{j\omega t}$ du sujet.

### Q18
#### Solution

Prenons $H=H_m\cos\omega t$, où $H_m=N_t I_{\max}/\ell_t=4{,}8\times10^4\,\mathrm{A\,m^{-1}}$. La partie réelle du champ complexe donne

$$B=\mu_0H_m(\mu'_r\cos\omega t+\mu''_r\sin\omega t).$$

Le cycle dans le plan $(H,B)$ est l'**ellipse** d'équation

$$\left(\frac{H}{H_m}\right)^2+
\left(\frac{B/\mu_0-\mu'_r H}{\mu''_r H_m}\right)^2=1.$$

Elle est étroite, inclinée suivant une pente voisine de $\mu_0\mu'_r$, et parcourue dans le sens trigonométrique. Quand $H$ s'annule en décroissant, $B=+B_r$ ; quand $B$ s'annule ensuite, $H=-H_c$. Les valeurs absolues des intersections avec les axes sont

$$\begin{aligned}
\boxed{B_r}&=\mu_0\mu''_rH_m\simeq0{,}24\,\mathrm T,\\
\boxed{H_c}&=\frac{\mu''_r H_m}{\sqrt{(\mu'_r)^2+(\mu''_r)^2}}
\simeq1{,}9\times10^2\,\mathrm{A\,m^{-1}} .
\end{aligned}$$

### Q19
#### Solution

La puissance consommée en Q17 est dissipée dans le matériau. Avec $S_t=6{,}0\times10^{-5}\,\mathrm{m^2}$, $L_0=1{,}51\times10^{-4}\,\mathrm H$ et $I_{\mathrm{eff}}=I_{\max}/\sqrt2$,

$$\boxed{P_{\mathrm{diss}}=2\pi f_0 L_0\mu''_r\,\frac{I_{\max}^2}{2}\simeq13{,}7\,\mathrm W}$$

C'est une **perte magnétique de cycle** : l'énergie dissipée par unité de volume et par période est $\oint H\,\mathrm dB$. Elle traduit l'hystérésis dynamique représentée par $\mu''_r$, et non la résistance du bobinage.

## Partie II — Le transformateur piézoélectrique

**II.A – L'effet piézoélectrique**

### Q20
#### Solution

La face inférieure est positive si le réseau des cations y dépasse celui des anions, négative dans le cas inverse. **Le signe ne se déduit pas de la compression seule** : la position relative des deux réseaux n'est pas conservée sur la figure 7b extraite.

Notons $\sigma$ la charge surfacique piézoélectrique algébrique du bas ; la face supérieure porte $-\sigma$. Par invariance dans le plan et par symétrie, le champ est normal aux faces. Les deux nappes opposées ne créent pas de champ extérieur dans le modèle infini. Un pilulier à travers la face du bas, avec le diélectrique de permittivité $\varepsilon_0\varepsilon_r$ et $z$ orienté vers le haut, donne $\varepsilon_0\varepsilon_r E_z=\sigma$. Ainsi,

$$\boxed{\vec E=\frac{\sigma}{\varepsilon_0\varepsilon_r}\,\vec u_z}$$

### Q21
#### Solution

Chaque couche est soumise à la même différence de potentiel $U$. Le champ uniforme se calcule en divisant la tension par l'épaisseur **d'une couche**. Pour les mêmes polarités orientées,

$$\begin{aligned}
\vec E_2&=2\vec E_{\mathrm{ext}},\\
\vec E_N&=N\vec E_{\mathrm{ext}} .
\end{aligned}$$

Sa norme vaut **$N|U|/d$**, dirigée de l'électrode positive vers l'électrode négative. On produit la même déformation avec une tension $N$ fois plus faible qu'en monocouche.

### Q22
#### Solution

En amplitude, $\delta_p=|\beta|N|U_p|/d$. Au secondaire de même épaisseur totale, $|U_s|=d\,\delta_s/|\beta|$. Pour $\delta_s=\delta_p$,

$$\boxed{m=\frac{|U_s|}{|U_p|}=N}$$

**Pas de transformation de puissance en continu** : après le transitoire, une tension constante n'entretient pas de vibration. Une charge ou une tension statique à vide sous contrainte ne constitue pas un transfert continu d'énergie à une charge.

**II.B – Propagation de la déformation**

### Q23
#### Solution

$\partial_x\xi$ est un allongement relatif, sans dimension. $K$ a donc la dimension d'une pression, $[K]=\mathrm M\,\mathrm L^{-1}\mathrm T^{-2}$, et s'exprime en pascals. Par action et réaction à l'interface droite,

$$\vec F^+(x+\mathrm dx,t)=SK\,\partial_x\xi(x+\mathrm dx,t)\,\vec u_x.$$

En ajoutant $\vec F^-(x,t)$ et en développant au premier ordre :

$$\boxed{\mathrm d\vec F_r=SK\,\partial_{xx}\xi(x,t)\,\mathrm dx\,\vec u_x}$$

### Q24
#### Solution

La deuxième loi de Newton donne $\rho S\,\mathrm dx\,\partial_{tt}\xi=SK\,\mathrm dx\,\partial_{xx}\xi$. On obtient l'**équation de d'Alembert** à une dimension :

$$\boxed{\partial_{xx}\xi-\frac{1}{c^2}\partial_{tt}\xi=0}$$

La célérité longitudinale est **$c=\sqrt{K/\rho}$**.

### Q25
#### Solution

Le déplacement imposé à gauche donne $A+B=\xi_0$. L'extrémité droite est libre de contrainte : $\partial_x\underline\xi(L,t)=0$, donc $B=Ae^{-2jkL}$. Hors résonance,

$$\begin{aligned}
D&=1+e^{-2jkL},\\
A&=\frac{\xi_0}{D},\\
B&=\frac{\xi_0e^{-2jkL}}{D}.
\end{aligned}$$

La solution est donc

$$\boxed{\underline\xi_p(x,t)=\frac{\xi_0 e^{j\omega t}}{D}
\left[e^{-jkx}+e^{-jk(2L-x)}\right]}$$

Le premier terme est l'onde incidente de trajet $x$, le second l'onde revenue du bout libre après un trajet $2L-x$. Au point de réflexion, leurs déplacements sont en phase : **$\Delta\varphi=0$ modulo $2\pi$**.

### Q26
#### Solution

Le dénominateur est $D=2e^{-jkL}\cos(kL)$. Il s'annule pour $kL=(2n-1)\pi/2$ avec $n\geq1$. Comme $k=\omega/c$,

$$\boxed{f_n=\frac{(2n-1)c}{4L}\qquad(n=1,2,\ldots)}$$

Pour le PZT, $c=\sqrt{K_{\mathrm{PZT}}/\rho_{\mathrm{PZT}}}\simeq5{,}1\times10^3\,\mathrm{m\,s^{-1}}$. La fréquence minimale, notée $f_0$ dans la question, est **$c/(4L)\simeq63\,\mathrm{kHz}$**. Le modèle sans pertes n'admet pas de réponse harmonique forcée bornée à résonance. De très grandes amplitudes peuvent entraîner la fatigue ou la rupture du solide.

### Q27
#### Solution

La force dissipative ajoute $-\rho S\,\mathrm dx\,\partial_t\xi/\tau$ au bilan de Q24. Après division par la masse de la tranche,

$$\boxed{\partial_{tt}\xi+\frac{1}{\tau}\partial_t\xi-c^2\partial_{xx}\xi=0}$$

### Q28
#### Solution

Par substitution de l'onde $e^{j(\omega t-kx)}$ dans cette équation,

$$\boxed{k^2=\frac{\omega^2-j\omega/\tau}{c^2}}$$

La partie imaginaire avec $k=k'-jk''$ donne $2k'k''=\omega/(c^2\tau)$. Pour l'onde vers $+x$, $k'\simeq\omega/c$ entraîne

$$\boxed{k''\simeq\frac{1}{2c\tau}}$$

L'amplitude décroît comme $e^{-k''x}$.

### Q29
#### Solution

À faibles pertes, la phase de propagation, fixée par $k'$, est peu modifiée : **les fréquences des pics restent voisines des résonances sans pertes**, avec un léger décalage possible. L'atténuation sur le trajet aller-retour empêche la divergence : **les pics sont finis, moins hauts et élargis**.

### Q30
#### Solution

**a.** Le texte du document réponse indique une **puissance maximale mesurée de $4{,}5\,\mathrm{mW}$**. Sur les simulations, il faut relever l'abscisse $x_*$ du maximum de la figure A(a), puis le rendement $\eta_*$ en fraction à la **même abscisse** sur A(c). Pour la puissance de sortie $P_*$ au maximum,

$$\begin{aligned}
P_e&=\frac{P_*}{\eta_*},\\
P_{\mathrm{perdue}}&=P_*\left(\frac{1}{\eta_*}-1\right).
\end{aligned}$$

L'échelle du rendement est celle de la dizaine de pour cent : les pertes sont importantes devant la puissance utile. $20\,\mathrm V$ multiplié par le courant efficace donne une puissance **apparente**, non nécessairement la puissance d'entrée active.

**b.** En posant $x=\log_{10}(R_c/(1\,\mathrm{k}\Omega))$, le contrôle point par point est

$$\boxed{\frac{P_s}{1\,\mathrm{mW}}=\frac{(U_{s,\mathrm{eff}}/(1\,\mathrm V))^2}{10^x}}$$

Par exemple, à $4{,}5\,\mathrm{mW}$ il faut $U_{s,\mathrm{eff}}=\sqrt{4{,}5\times10^x}\,\mathrm V$. Les courbes A(a–d) ne sont pas conservées : ni $\eta_*$ ni un couple tension-abscisse ne peuvent être lus pour achever les deux vérifications numériques.

## Partie III — Mesures de champs magnétiques avec un capteur Fluxgate

**III.A – Sans champ extérieur**

### Q31
#### Solution

On adopte le modèle du solénoïde long et l'orientation dans laquelle un courant positif excite le barreau vers $+z$. Par symétrie le champ est axial. Sur un contour d'Ampère rectangulaire de longueur axiale $a$, avec un côté intérieur et le retour dans le champ extérieur négligé, la circulation vaut $Ha$. Le courant libre enlacé est $na I_e$. Ainsi,

$$\boxed{\vec H=n I_{0e}\cos(\omega t)\,\vec u_z}$$

### Q32
#### Solution

Dans le domaine linéaire,

$$\boxed{\vec B=\mu_0\mu_r n I_e\,\vec u_z}$$

Notons $S_f=\pi D^2/4$. Avec la polarité de mesure $u_s=-N_fS_f\,\mathrm dB/\mathrm dt$, la loi de Faraday donne

$$\boxed{u_s(t)=\mu_0\mu_r n N_f\frac{\pi D^2}{4}\,I_{0e}\omega\sin(\omega t)}$$

Inverser les bornes de mesure inverse ce signal.

### Q33
#### Solution

Posons $\theta=\omega t$ et $C=2\mu_0H_0N_fS_f\omega$, puisque $n I_{0e}=2H_0$. Dans le domaine linéaire, $\mathrm dB/\mathrm dH=\mu_0\mu_r$. Dans le domaine saturé, $M$ est constant mais $B=\mu_0(H+M)$ varie encore avec une pente $\mu_0$. De part et d'autre des seuils,

$$u_s(t)=
\begin{cases}
C\mu_r\sin\theta,&|\cos\theta|<1/2,\\
C\sin\theta,&|\cos\theta|>1/2 .
\end{cases}$$

**La saturation divise le gain différentiel par 4000**, elle ne l'annule pas.

### Q34
#### Solution

Voici les tracés de la figure B sous forme de tableau, avec $b=B/(\mu_0 H_0)$ et $v=u_s/C$. Les valeurs de $b$ se raccordent continûment ; pour $v$ on prend les limites de chaque intervalle.

| Intervalle de $\theta$ | $b$ | $v$ |
|---|---|---|
| $0$ à $\pi/3$ | $2\cos\theta+\mu_r-1$ | $\sin\theta$ |
| $\pi/3$ à $2\pi/3$ | $2\mu_r\cos\theta$ | $\mu_r\sin\theta$ |
| $2\pi/3$ à $4\pi/3$ | $2\cos\theta-(\mu_r-1)$ | $\sin\theta$ |
| $4\pi/3$ à $5\pi/3$ | $2\mu_r\cos\theta$ | $\mu_r\sin\theta$ |
| $5\pi/3$ à $2\pi$ | $2\cos\theta+\mu_r-1$ | $\sin\theta$ |

**$B$ présente deux quasi-paliers** séparés par des variations rapides. **$u_s$ présente deux impulsions de signes opposés**, centrées en $\pi/2$ et $3\pi/2$.

**III.B – Avec un champ d'excitation extérieur**

### Q35
#### Solution

Avant correction de longueur finie,

$$\boxed{\vec H=(H_{\mathrm{ext}}+2H_0\cos\theta)\,\vec u_z}$$

Le champ oscille entre $H_{\mathrm{ext}}-2H_0$ et $H_{\mathrm{ext}}+2H_0$. La figure C se décode donc comme suit :

| Observation des domaines saturés sur une période | Proposition |
|---|---|
| Saturation positive atteinte, saturation négative non atteinte | **a** : $H_{\mathrm{ext}}>H_0$ |
| Deux saturations, plus de temps en saturation positive | **b** : $0<H_{\mathrm{ext}}<H_0$ |
| Deux saturations, plus de temps en saturation négative | **c** : $-H_0<H_{\mathrm{ext}}<0$ |
| Saturation négative atteinte, saturation positive non atteinte | **d** : $H_{\mathrm{ext}}<-H_0$ |

Les tracés de C manquent : **les seules graduations ne permettent pas de choisir la lettre**.

### Q36
#### Solution

À une commutation repérée à la phase $\theta_s$, on a $H=sH_0$, où $s=+1$ au seuil positif et $s=-1$ au seuil négatif. Ainsi,

$$\boxed{\frac{H_{\mathrm{ext}}}{H_0}=s-2\cos\theta_s}$$

On peut aussi lire un passage de $B$ par zéro, donc de $H$ par zéro : le rapport vaut alors $-2\cos\theta$ à cette phase. Aucune de ces abscisses n'est lisible sur C.

### Q37
#### Solution

Le meilleur indicateur est **la deuxième harmonique**, pratiquement nulle à champ nul. Pour $H_{\mathrm{ext}}/H_0=+0{,}1$ puis $-0{,}1$, sa partie imaginaire passe respectivement à $+2{,}787$ puis $-2{,}775$. Une mesure de phase référencée à l'excitation permet donc de **connaître le signe**, contrairement à une mesure de module seul.

En soustrayant le résidu à zéro $0{,}006$, la variation de partie imaginaire vaut $2{,}781$ à $+0{,}1$ et $5{,}452$ à $+0{,}2$. Le double de la première variation serait $5{,}562$ : **la proportionnalité est approchée aux faibles champs, pas exacte**.

### Q38
#### Solution

Dans la loi d'aimantation il faut utiliser le champ **intérieur** : $M=(\mu_r-1)H_r$. La relation de démagnétisation donne

$$\boxed{H_r=\frac{H_{\mathrm{ext}}}{1+4\pi\alpha(\mu_r-1)}}$$

Le champ magnétique extérieur appliqué, défini dans l'air, vaut $B_{\mathrm{ext}}=\mu_0H_{\mathrm{ext}}$. Par conséquent,

$$\boxed{H_r=\frac{B_{\mathrm{ext}}}{\mu_0[1+4\pi\alpha(\mu_r-1)]}}$$

### Q39
#### Solution

Le champ de bruit d'excitation vaut $H_b=N_f i_b/\ell\simeq2{,}73\times10^{-3}\,\mathrm{A\,m^{-1}}$. Au seuil, $|H_r|=1{,}10H_b$, d'où

$$\boxed{B_{\min}=1{,}10\,\mu_0\frac{N_f i_b}{\ell}\,[1+4\pi\alpha(\ell/D)(\mu_r-1)]}$$

Avec $\ell/D=13{,}0/2{,}25\simeq5{,}78$ et $\mu_r=4000$, il reste

$$B_{\min}\simeq(3{,}79\,\mathrm{nT})[1+5{,}03\times10^4\,\alpha(5{,}78)].$$

Il faut lire **l'ordonnée de la courbe** de la figure 13 pour $\eta=5{,}78$. Les graduations logarithmiques sont présentes, mais pas la courbe : le facteur correctif ne peut pas être chiffré.

## Bilan

Le courant à vide du premier transformateur dépend de la **pente de la tension**, tandis que ses pertes magnétiques dépendent de la **partie imaginaire de la perméabilité**. Le gain piézoélectrique idéal provient du nombre de couches ; le transfert mécanique est sélectif en fréquence et limité par les pertes. Enfin, le fluxgate transforme un champ constant en une **deuxième harmonique mesurable en amplitude et en phase**.
