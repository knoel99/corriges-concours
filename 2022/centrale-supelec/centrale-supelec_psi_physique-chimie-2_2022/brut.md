# Centrale-Supélec PSI — Physique-chimie 2 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/15118a14c378bda8fdd8e1e987f397b51be21660#diff-0f5aba18a8609996d6adc6fcf266b4b2614c2a752d8e0a9e8337b5da9b23dced) |

## Présentation du sujet

L’épreuve étudie la sécurité du *Deepsea Challenger* à 10,9 km de profondeur : pression et flottabilité (Q1–Q7), atmosphère du pilote (Q8–Q10), libération du ballast par corrosion (Q11–Q15), puis communication par radio ou par ondes acoustiques (Q16–Q43).

## Partie I — Pression et plongée

### I.A – Pression hydrostatique

### Q1
#### Solution

C’est le bilan des forces par unité de volume sur une particule fluide au repos. Le terme $\rho\vec g$ est le poids volumique et $-\nabla P$ la résultante volumique des forces de pression exercées par le fluide voisin. Tous deux s’expriment en $\mathrm{N\,m^{-3}}$. **Les forces de pression compensent le poids.**

### Q2
#### Solution

L’axe $Oz$ étant descendant, la projection du bilan donne $\mathrm dP/\mathrm dz=\rho_0g$. Avec $P(0)=P_0$ :

$$\boxed{P(z)=P_0+\rho_0gz}$$

### Q3
#### Solution

À masse $m$ fixée, $V=m/\rho$, donc $\mathrm dV/V=-\mathrm d\rho/\rho$. Pour une transformation isotherme, la définition de $\chi_T$ donne ainsi

$$\boxed{\chi_T=\frac{1}{\rho}\left(\frac{\partial\rho}{\partial P}\right)_T}$$

### Q4
#### Solution

En combinant la relation précédente et la statique des fluides, on obtient $\mathrm d\rho/\mathrm dz=\chi_Tg\rho^2$. La dérivée de $1/\rho$ vaut donc $-\chi_Tg$. En intégrant depuis la surface :

$$\boxed{\rho(z)=\frac{\rho_0}{1-\rho_0\chi_Tgz}}$$

### Q5
#### Solution

La pression est obtenue en intégrant le poids volumique :

$$P(z)-P_0=\int_0^z\frac{\rho_0g}{1-\rho_0\chi_Tgu}\,\mathrm du.$$

Ainsi, dans le domaine $1-\rho_0\chi_Tgz>0$,

$$\boxed{P(z)=P_0-\frac{1}{\chi_T}\ln(1-\chi_T\rho_0gz)}$$

### Q6
#### Solution

À $z_{\max}$, le produit $\chi_T\rho_0gz_{\max}$ vaut $0{,}0481$. Avec $P_0\simeq 1{,}0\times10^5\ \mathrm{Pa}$, la formule de Q5 donne **$1{,}119\times10^8\ \mathrm{Pa}$**, contre $1{,}092\times10^8\ \mathrm{Pa}$ pour l’eau incompressible.

Par rapport à la mesure de $1{,}13\times10^8\ \mathrm{Pa}$, les écarts relatifs sont d’environ 1,0 % avec compressibilité et 3,4 % sans compressibilité.

**Le modèle compressible suffit pour une prévision à environ 1 % près**, mais sous-estime encore la pression d’environ $1{,}1\ \mathrm{MPa}$. Pour gagner en précision, on peut intégrer la loi hydrostatique avec une masse volumique dépendant de la pression, de la température et de la salinité locales, plutôt qu’avec une compressibilité constante dans une mer isotherme.

### I.B – Plongée et remontée

### Q7
#### Solution

On assimile chaque trajet à un mouvement vertical à vitesse limite, sans propulsion, dans une eau de masse volumique $\rho_0$. Les modules des vitesses sont

$$\begin{aligned}
v_d&=\frac{z_{\max}}{2{,}5\times3600\ \mathrm{s}}\simeq1{,}21\ \mathrm{m\,s^{-1}},\\
v_r&=\frac{z_{\max}}{70\times60\ \mathrm{s}}\simeq2{,}60\ \mathrm{m\,s^{-1}}.
\end{aligned}$$

On assimile la silhouette allongée de la figure 1 à un cylindre dont l’axe est parallèle au mouvement. On prend $S=\pi D_{\rm DC}^2/4\simeq3{,}50\ \mathrm{m^2}$ et on néglige d’abord la variation du volume déplacé $V_e$. Soient $M$ la masse initiale, $m_b$ la masse libérée et $F_d,F_r$ les normes des traînées. Les bilans projetés vers le bas s’écrivent

$$\begin{aligned}
Mg-\rho_0gV_e-F_d&=0,\\
(M-m_b)g-\rho_0gV_e+F_r&=0.
\end{aligned}$$

Par soustraction, avec $C_d$ et $C_r$ les coefficients de traînée à la descente et à la remontée, on obtient

$$\boxed{m_b=\frac{\rho_0S}{2g}\left(C_dv_d^2+C_rv_r^2\right)}$$

Numériquement, $m_b\simeq(0{,}267\,C_d+1{,}22\,C_r)\ \mathrm{t}$. L’allongement $H_{\rm DC}/D_{\rm DC}\simeq3{,}5$ conduit à prendre $C_d\simeq C_r\simeq0{,}87$ d’après le cas (c) de la figure 2. On obtient **une masse larguée de l’ordre de la tonne, soit $1{,}3\ \mathrm t$ dans ce modèle**. Cela représente environ 5 % de la masse d’eau déplacée par le cylindre équivalent, $\rho_0 S H_{\rm DC}\simeq26\ \mathrm t$.

Si le ballast extérieur déplaçait un volume non négligeable $\Delta V$, le calcul donnerait $m_b-\rho_0\Delta V$ au lieu de $m_b$.

## Partie II — Risque d’hypoxie

### Q8
#### Solution

En fractions molaires ou volumiques, l’air sec contient environ **78 % de diazote, 21 % de dioxygène, 0,93 % d’argon** et des gaz en traces, dont environ 0,04 % de dioxyde de carbone. La teneur en vapeur d’eau est variable.

### Q9
#### Solution

On suppose l’air assimilable à un gaz parfait, homogène avant chaque inspiration, à température et volume libre $V$ constants. Le volume inspiré contient $n_iV_p/V$ de dioxygène, dont seul un quart disparaît du gaz après expiration. Par conséquent,

$$\boxed{n_{i+1}=n_i\left(1-\frac{V_p}{4V}\right)}$$

La quantité totale de gaz reste constante dans le modèle puisque le $\mathrm{CO_2}$ remplace mole pour mole le $\mathrm{O_2}$ consommé. Comme $P_{\mathrm O_2,i}=n_iRT/V$,

$$\boxed{P_{\mathrm O_2,i}=P_{\mathrm O_2,0}\left(1-\frac{V_p}{4V}\right)^i}$$

### Q10
#### Solution

Posons $q=1-V_p/(4V)$ et $P_\ell=8{,}0\times10^3\ \mathrm{Pa}$. Le rang réel du seuil est

$$i_\ell=\frac{\ln(P_\ell/P_{\mathrm O_2,0})}{\ln q}.$$

La première inspiration après laquelle la pression est inférieure ou égale au seuil a pour rang $N=\lceil i_\ell\rceil$. Les $N-1$ premiers cycles se terminent strictement au-dessus du seuil. La durée jusqu’au franchissement est $N/f$.

En assimilant le volume libre au volume intérieur de l’habitacle sphérique de la figure 1, $\pi D^3/6\simeq678\ \mathrm L$, et en prenant $P_{\mathrm O_2,0}\simeq0{,}21P_0\simeq2{,}1\times10^4\ \mathrm{Pa}$, on trouve

$$\boxed{N\simeq5{,}2\times10^3\ \text{inspirations}}$$

$$\boxed{t_\ell\simeq2{,}1\times10^4\ \mathrm s\simeq5{,}8\ \mathrm h}$$

C’est une **estimation haute du temps avant le seuil d’hypoxie** : le pilote et les équipements réduisent le volume d’air. Ce n’est pas une durée de survie médicale, notamment en raison de l’accumulation de $\mathrm{CO_2}$.

## Partie III — Système de libération du ballast

### Q11
#### Solution

Sur la tige, le métal réducteur s’oxyde :

$$\mathrm{AZ31(s)}\longrightarrow\mathrm{AZ31}^{2+}\mathrm{(aq)}+2\,\mathrm e^-.$$

Sur le nickel, l’eau se réduit ; les bulles sont du dihydrogène :

$$2\,\mathrm{H_2O(l)}+2\,\mathrm e^-\longrightarrow\mathrm{H_2(g)}+2\,\mathrm{OH^- (aq)}.$$

Le nickel sert de cathode sans être consommé. Le bilan est

$$\boxed{\mathrm{AZ31(s)}+2\,\mathrm{H_2O(l)}\longrightarrow\mathrm{AZ31}^{2+}\mathrm{(aq)}+\mathrm{H_2(g)}+2\,\mathrm{OH^- (aq)}}$$

### Q12
#### Solution

Soient $a$ le rayon et $\ell$ la longueur de la tige cylindrique. L’eau est en excès et le coefficient stœchiométrique du métal vaut un. L’avancement maximal est donc la quantité initiale de métal :

$$\boxed{\xi_{\max}=\frac{\rho_{\rm AZ31}\pi a^2\ell}{M_{\rm AZ31}}}$$

### Q13
#### Solution

Le courant de corrosion est le courant anodique total. Si la densité de courant est uniforme sur la surface mouillée $S_A$ de la tige,

$$\boxed{i_{\rm corr}(0)=S_Aj_{\rm AZ31}(E_{\rm corr})}$$

Pour la seule surface latérale, $S_A=2\pi a\ell$. Plus généralement, il faut intégrer la densité de courant normal sur la surface active.

### Q14
#### Solution

Pour deux anneaux toriques de rayons $R$ et $r$ au sens du formulaire, la surface cathodique vaut $S_N\simeq8\pi^2rR$, en négligeant les contacts masqués. Les métaux étant reliés, on détermine leur potentiel commun de corrosion par l’annulation du courant total :

$$S_Aj_{\rm AZ31}(E_{\rm corr})=-S_Nj_{\rm Ni}(E_{\rm corr}).$$

On doit donc croiser, en fonction de $E$, les courbes $j_{\rm AZ31}$ et $-(S_N/S_A)j_{\rm Ni}$. Avec le courant initial ainsi obtenu et supposé constant, la loi de Faraday donne

$$\boxed{t_0=\frac{2\mathcal F\,\xi_{\max}}{i_{\rm corr}(0)}}$$

L’échelle de la figure 3 donne $a\simeq1{,}9\ \mathrm{mm}$ et $\ell\simeq15\ \mathrm{mm}$. Les rayons extérieur et intérieur d’un anneau valent environ $5{,}8$ et $3{,}0\ \mathrm{mm}$, d’où $R\simeq4{,}4\ \mathrm{mm}$ et $r\simeq1{,}4\ \mathrm{mm}$. On obtient

$$\begin{aligned}
S_A &\simeq 1{,}8\ \mathrm{cm^2},\\
S_N &\simeq 4{,}9\ \mathrm{cm^2},\\
\xi_{\max} &\simeq 1{,}2\times10^{-2}\ \mathrm{mol}.
\end{aligned}$$

En multipliant le module de la branche cathodique de la figure 4 par $S_N/S_A\simeq2{,}7$, on lit $E_{\rm corr}\simeq-640\ \mathrm{mV}$ et $j_{\rm AZ31}(E_{\rm corr})\simeq2{,}3\times10^{-2}\ \mathrm{A\,cm^{-2}}$. Le courant initial vaut donc environ $4{,}1\times10^{-2}\ \mathrm A$, d’où

$$\boxed{t_0\simeq5{,}7\times10^4\ \mathrm s\simeq16\ \mathrm h}$$

Ce délai dépasse largement les $2\ \mathrm h\ 30\ \mathrm{min}$ de descente. Même en ajoutant les $70\ \mathrm{min}$ de remontée, la durée reste inférieure aux $50\ \mathrm h$ d’autonomie du contrôle d’atmosphère en fonctionnement normal. La marge suppose que ce contrôle reste alimenté.

### Q15
#### Solution

À attaque uniforme, la surface anodique diminue. À densité anodique constante, le courant total diminue donc. Même en réajustant le potentiel mixte, pour des branches de polarisation usuelles et une surface de nickel constante, il faut déplacer le potentiel vers des valeurs plus positives : le module du courant cathodique, égal au courant de corrosion, diminue. La même charge $2\mathcal F\xi_{\max}$ est alors transférée plus lentement. **La dissolution complète prend plus de temps que dans l’estimation à courant initial constant.** Une rupture mécanique avant dissolution complète serait un autre critère de largage.

## Partie IV — Communication

### IV.A – Communication par ondes radio dans l’eau de mer

### Q16
#### Solution

Pour ce conducteur ohmique isotrope,

$$\boxed{\vec j=\gamma\vec E}$$

### Q17
#### Solution

La conservation locale de la charge s’écrit $\partial_t\rho+\nabla\cdot\vec j=0$. Avec la loi d’Ohm et $\nabla\cdot\vec E=\rho/\epsilon$ dans le milieu homogène :

$$\boxed{\partial_t\rho+\frac{\rho}{\tau}=0}$$

Le temps de relaxation de la charge volumique libre est $\boxed{\tau=\epsilon/\gamma}$.

### Q18
#### Solution

On trouve $\tau=\epsilon_r\epsilon_0/\gamma\simeq1{,}33\times10^{-10}\ \mathrm s$. À position fixée, la charge initiale est multipliée par $\exp(-t/\tau)$. Or, jusqu’à $1{,}00\ \mathrm{MHz}$, la période est au moins $10^{-6}\ \mathrm s$, très supérieure à $\tau$. **Après le transitoire, on prend $\rho=0$ dans le volume du conducteur.**

### Q19
#### Solution

L’équation de Maxwell-Ampère est

$$\nabla\times\vec B=\mu_0\left(\gamma\vec E+\epsilon\,\partial_t\vec E\right).$$

Les densités de courant de conduction et de déplacement sont respectivement $\gamma\vec E$ et $\epsilon\,\partial_t\vec E$. En régime harmonique, le rapport de l’amplitude de la seconde à celle de la première est $\epsilon\omega/\gamma$. Le courant de déplacement domine pour $\omega>\omega_c$, avec

$$\boxed{\omega_c=\frac{\gamma}{\epsilon}\simeq7{,}53\times10^9\ \mathrm{rad\,s^{-1}}}$$

### Q20
#### Solution

Pour $\omega\ll\omega_c$, on néglige le courant de déplacement. Le rotationnel de Maxwell-Faraday donne $\nabla\times(\nabla\times\vec E)=-\partial_t(\nabla\times\vec B)$. Comme $\nabla\cdot\vec E=0$, il vient

$$\boxed{\Delta\vec E=\mu_0\gamma\,\partial_t\vec E}$$

C’est une **équation de diffusion**, de diffusivité $1/(\mu_0\gamma)$.

### Q21
#### Solution

L’équation de diffusion impose $k^2=-\mathrm i\mu_0\gamma\omega$. Pour la convention $\exp[\mathrm i(\omega t-kz)]$, la racine qui se propage et s’atténue vers $z>0$ est

$$\boxed{k=\frac{1-\mathrm i}{\delta}}$$

À $f=1{,}0\ \mathrm{MHz}$, $\delta=(\pi\mu_0\gamma f)^{-1/2}\simeq\boxed{0{,}225\ \mathrm m}$.

### Q22
#### Solution

Posons $\phi=\omega t-z/\delta$. Le champ réel a pour composante $E_x=E_0e^{-z/\delta}\cos\phi$. Par Maxwell-Faraday, les champs complexes vérifient $\underline B_y=(k/\omega)\underline E_x$. En prenant la partie réelle :

$$B_y=\frac{E_0}{\omega\delta}e^{-z/\delta}(\cos\phi+\sin\phi).$$

Le vecteur de Poynting $\vec E\times\vec B/\mu_0$ est donc

$$\boxed{\vec\Pi(z,t)=\frac{E_0^2}{\mu_0\omega\delta}e^{-2z/\delta}\cos\phi\,(\cos\phi+\sin\phi)\,\vec e_z}$$

Comme $\langle\cos^2\phi\rangle=1/2$ et $\langle\sin\phi\cos\phi\rangle=0$ :

$$\boxed{\langle\vec\Pi(z,t)\rangle=\frac{E_0^2}{2\mu_0\omega\delta}e^{-2z/\delta}\,\vec e_z}$$

### Q23
#### Solution

À $1{,}0\ \mathrm{MHz}$, pour $L=10\ \mathrm m$,

$$\boxed{\frac{\|\langle\vec\Pi(z+L,t)\rangle\|}{\|\langle\vec\Pi(z,t)\rangle\|}=e^{-2L/\delta}\simeq2\times10^{-39}}$$

### Q24
#### Solution

**Non à ces fréquences.** L’atténuation rend déjà le flux énergétique négligeable sur dix mètres, alors que la liaison doit franchir près de onze kilomètres d’eau.

### IV.B – Communication par ondes acoustiques

### IV.B.1) Équation de propagation de l’onde acoustique

### Q25
#### Solution

Les perturbations sont faibles : $|p|\ll P_0$, $|\mu|\ll\rho_0$ et $|v|\ll c$. On ne garde que les termes du premier ordre autour d’un fluide homogène au repos. L’évolution de la particule fluide est supposée **isentropique** : échanges thermiques et dissipation négligeables pendant le passage de l’onde.

### Q26
#### Solution

La conservation de la masse, linéarisée, donne

$$\boxed{\partial_t\mu+\rho_0\,\partial_zv=0}$$

Le bilan de quantité de mouvement, sans pesanteur ni viscosité, donne

$$\boxed{\rho_0\,\partial_tv=-\partial_zp}$$

La loi thermodynamique locale, linéarisée à entropie constante, donne

$$\boxed{\mu=\rho_0\chi_Sp}$$

### Q27
#### Solution

En dérivant la conservation de la masse par rapport au temps et en substituant l’équation du mouvement, on obtient $\partial_t^2\mu-\partial_z^2p=0$. La relation isentropique conduit à l’équation de d’Alembert

$$\boxed{\partial_z^2p-\rho_0\chi_S\,\partial_t^2p=0}$$

### Q28
#### Solution

Par identification du coefficient de $\partial_t^2p$ à $1/c^2$,

$$\boxed{c=\frac{1}{\sqrt{\rho_0\chi_S}}\simeq1{,}55\times10^3\ \mathrm{m\,s^{-1}}}$$

### IV.B.2) Relation de passage à l’interface d’un milieu stratifié

### Q29
#### Solution

Pour une onde plane harmonique, l’équation de d’Alembert impose $\|\vec k\|^2=\omega^2/c^2$. Les ondes incidente et réfléchie ont même pulsation et se propagent dans le même milieu isotrope. Ainsi,

$$\boxed{\|\vec k_i\|=\|\vec k_r\|=\frac{\omega}{c_1}}$$

$$\boxed{k_t=\frac{\omega}{c_2}}$$

### Q30
#### Solution

Sur l’interface, la surpression totale est continue : $p_i(P,t)+p_r(P,t)=p_t(P,t)$. En divisant par le facteur de phase incident, on trouve

$$\boxed{p_{i0}+p_{r0}\exp\!\left[\mathrm i(\vec k_i-\vec k_r)\cdot\overrightarrow{OP}\right]=p_{t0}\exp\!\left[\mathrm i(\vec k_i-\vec k_t)\cdot\overrightarrow{OP}\right]}$$

### Q31
#### Solution

Le module du membre de droite est constant sur l’interface. Pour des ondes incidente et réfléchie d’amplitudes non nulles, le module du membre de gauche varierait avec $P$ si la phase relative variait : son carré contient un terme d’interférence sinusoïdal. Cette phase est donc constante, et nulle en $O$. Il en va alors de même de la phase du membre de droite pour une onde transmise non nulle. Ainsi, pour tout $P$ du plan,

$$\boxed{(\vec k_i-\vec k_r)\cdot\overrightarrow{OP}=(\vec k_i-\vec k_t)\cdot\overrightarrow{OP}=0}$$

### Q32
#### Solution

Les projections tangentielles des trois vecteurs d’onde sont identiques. En particulier $k_{r,y}=k_{t,y}=0$, puisque $k_{i,y}=0$. La réflexion conserve la norme de $\vec k$ et inverse le signe de sa composante normale. Avec la convention des angles algébriques du sujet :

$$\boxed{\theta_r=-\theta_i}$$

En transmission, $k_i\sin\theta_i=k_t\sin\theta_t$, donc

$$\boxed{\frac{\sin\theta_i}{c_1}=\frac{\sin\theta_t}{c_2}}$$

On retrouve les **lois de Snell-Descartes** : coplanarité, réflexion et réfraction.

### IV.B.3) Propagation d’une onde acoustique dans un milieu inhomogène

### Q33
#### Solution

En appliquant la réfraction à des couches horizontales successives, on conserve la lenteur tangentielle :

$$\boxed{\frac{\sin\theta(z)}{c(z)}=\frac{\sin\theta_0}{c_0}}$$

De façon équivalente, $n(z)\sin\theta(z)=\sin\theta_0$.

### Q34
#### Solution

Quand $c$ augmente en descendant, $|\sin\theta|$ augmente pour un rayon oblique. **Les rayons s’écartent de la verticale**, de part et d’autre du rayon exactement vertical, qui n’est pas dévié.

```text
surface          O             x →
                /│\
               / │ \
             _/  │  \_
          __/    │    \__
                 ↓ z
```

Si $|\sin\theta|$ atteint un, la tangente devient horizontale : c’est la limite de pénétration du rayon dans une couche où la célérité continue à croître.

### Q35
#### Solution

Notons $H=z_{\max}$ et $c_{\max}=\max_{0\le z\le H}c(z)$. Il faut que $|\sin\theta_0|c(z)/c_0$ ne dépasse pas un sur le trajet, sans point de retournement avant le fond. L’angle limite à la verticale vaut donc

$$\boxed{\theta_{0,\max}=\arcsin\!\left(\frac{c_0}{c_{\max}}\right)}$$

Sur la figure 6, on lit $c_0\simeq1545\ \mathrm{m\,s^{-1}}$. Le maximum jusqu’à $H$ est atteint au fond, avec $c_{\max}\simeq1650\ \mathrm{m\,s^{-1}}$. On obtient **$\theta_{0,\max}\simeq69{,}5^\circ$**. Le rayon limite arrive au fond à incidence rasante.

### Q36
#### Solution

L’angle étant compté à partir de la verticale, la tangente au rayon vérifie $\mathrm dx/\mathrm dz=\tan\theta$. Ainsi, pour un rayon non vertical,

$$\boxed{\frac{\mathrm dz}{\mathrm dx}=\cot\theta}$$

### Q37
#### Solution

En remplaçant $\sin\theta$ par $\sin\theta_0/n(z)$ dans $\tan^2\theta=\sin^2\theta/(1-\sin^2\theta)$, on obtient

$$\boxed{\tan^2\theta(z)=\frac{\sin^2\theta_0/n^2(z)}{1-\sin^2\theta_0/n^2(z)}}$$

### Q38
#### Solution

Par Q36, la pente au carré est l’inverse de l’expression précédente :

$$\boxed{\left(\frac{\mathrm dz}{\mathrm dx}\right)^2=\left(\frac{n(z)}{\sin\theta_0}\right)^2-1}$$

Le cas $\theta_0=0$ correspond séparément à la droite verticale $x=\mathrm{constante}$.

### Q39
#### Solution

On approxime le profil supérieur par une droite. Avec $h=1000\ \mathrm m$ et $c_h=c(h)$ :

$$\boxed{c(z)\simeq c_0+a_1z,\qquad a_1=\frac{c_h-c_0}{h}}$$

La figure 6 donne $c_0\simeq1545\ \mathrm{m\,s^{-1}}$ et $c_h\simeq1482\ \mathrm{m\,s^{-1}}$. La pente vaut donc **$a_1\simeq-6{,}3\times10^{-2}\ \mathrm{s^{-1}}$**.

### Q40
#### Solution

Pour la couche profonde, on raccorde une deuxième approximation affine à la première :

$$\boxed{c(z)\simeq c_h+a_2(z-h),\qquad a_2=\frac{c(H)-c_h}{H-h}}$$

Sur les $9{,}9\ \mathrm{km}$ qui séparent le raccord du fond, la célérité passe d’environ $1482$ à $1650\ \mathrm{m\,s^{-1}}$ sur la figure 6. La pente moyenne vaut donc **$a_2\simeq1{,}7\times10^{-2}\ \mathrm{s^{-1}}$**.

### Q41
#### Solution

Puisque $n=c_0/c$, on a $\mathrm dn/\mathrm dz=-c_0c'/c^2$. La relation fournie donne $R=c_0/|c'\sin\theta_0|$. Par conséquent,

$$\boxed{R_1=\frac{c_0}{|a_1\sin\theta_0|}}$$

$$\boxed{R_2=\frac{c_0}{|a_2\sin\theta_0|}}$$

Dans une couche de pente $a$, posons $b=a\sin\theta_0/c_0$. L’invariant donne $\mathrm d(\sin\theta)/\mathrm dz=b$. Comme $\mathrm dx/\mathrm dz=\tan\theta$, on a $\mathrm d(\cos\theta)/\mathrm dz=-b\,\mathrm dx/\mathrm dz$.

Ainsi, pour $b\ne0$, les coordonnées $x+\cos\theta/b$ et $z-\sin\theta/b$ sont constantes. Chaque point du trajet est à distance $1/|b|$ de ce point fixe.

**Le trajet est donc un arc de cercle dans chaque couche**, avec des courbures opposées si $a_1$ et $a_2$ sont de signes contraires. La tangente est continue au raccord car $c$ y est continue. Un rayon vertical reste rectiligne.

### Q42
#### Solution

Pour un déport $X=1\ \mathrm{km}$, la direction de la corde bateau–sous-marin fait avec la verticale l’angle $\alpha=\arctan(X/H)\simeq5{,}24^\circ$. Sur le trajet direct descendant, $X/H$ est la moyenne en profondeur de $\tan\theta$ en orientant $x$ vers le sous-marin. En un point du rayon, $\theta=\alpha$. L’invariant de Q33 donne alors la borne

$$\boxed{\sin|\theta_0|\le\frac{c_0}{c_{\min}}\sin\alpha}$$

La figure 6 donne $c_{\min}\simeq1482\ \mathrm{m\,s^{-1}}$ au voisinage de $h$. Avec $c_0\simeq1545\ \mathrm{m\,s^{-1}}$, la borne donne $|\theta_0|\lesssim5{,}47^\circ$. **On retient $6^\circ$ comme majorant.**

### Q43
#### Solution

À l’incidence majorante $\theta_b=6^\circ$, les rayons de Q41 sont minimaux parmi les incidences envisagées. Avec les pentes de Q39–Q40, on obtient

$$\boxed{R_1(6^\circ)\simeq2{,}3\times10^2\ \mathrm{km}}$$

$$\boxed{R_2(6^\circ)\simeq8{,}7\times10^2\ \mathrm{km}}$$

Les rayons sont très grands devant les épaisseurs respectives de $1$ et $9{,}9\ \mathrm{km}$. **On oriente donc l’émetteur vers le bas, à environ $5^\circ$ de la verticale, du côté du sous-marin.** Pour affiner le pointage, l’approximation des petits angles donne $\theta_0\simeq c_0X/\int_0^H c(z)\,\mathrm dz$ en radians, soit environ $5{,}2^\circ$ avec le profil affine par morceaux.

## Bilan

À 10,9 km, la compression de l’eau améliore sensiblement la prévision de pression. Le largage compense la somme des deux traînées à vitesse limite ; son délai galvanique dépend des **courants totaux** sur les deux métaux. L’air de la capsule ne représente que quelques heures de réserve en cas de panne complète. Enfin, la profondeur de peau exclut la radio au mégahertz, tandis que la réfraction acoustique laisse possible un trajet direct presque vertical.
