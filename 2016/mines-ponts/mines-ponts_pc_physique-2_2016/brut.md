# Mines-Ponts PC — Physique 2 2016 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L'épreuve « De la physique dans le tunnel de Fréjus » dure 4 heures, calculatrice autorisée. Elle comprend deux parties indépendantes : la température des roches, étudiée par diffusion thermique (Q1 à Q17), et la radioactivité $\alpha$, interprétée par effet tunnel (Q18 à Q34). Dans la première partie, $z$ est la profondeur, comptée positivement vers le bas.

## Partie I — Température dans le tunnel de Fréjus

### I.A. — Évolutions saisonnières de la température dans le sol

### Q1
#### Solution

Sur une période $\mathcal P=2\pi/\omega$, l'intégrale du cosinus est nulle. Ainsi,

$$\boxed{\langle T(0,t)\rangle=\theta_0=0\,{}^\circ\mathrm C}$$

Pour une amplitude $T_0\geq 0$, le maximum est $\theta_0+T_0$ et le minimum $\theta_0-T_0$. On peut proposer **une amplitude annuelle de l'ordre de $10\,\mathrm K$**, soit, dans ce modèle, des extrêmes de $+10\,{}^\circ\mathrm C$ et $-10\,{}^\circ\mathrm C$.

### Q2
#### Solution

Pour une surface orientée par la normale unitaire $\hat n$, l'énergie qui la traverse dans le sens de $\hat n$ pendant $dt$ est, avec la convention de l'énoncé,

$$\boxed{d\phi_Q=\vec j_Q\cdot\hat n\,dS\,dt}$$

La densité de flux thermique est une puissance par unité de surface : son unité est le $\mathrm{W\,m^{-2}}$ et sa dimension est $\mathsf{M\,T^{-3}}$.

### Q3
#### Solution

En conduction, à l'équilibre thermodynamique local, dans un milieu isotrope en régime de réponse linéaire, la loi de Fourier s'écrit

$$\boxed{\vec j_Q=-\kappa\,\vec\nabla T}$$

La chaleur s'écoule vers les températures décroissantes. Puisque le gradient s'exprime en $\mathrm{K\,m^{-1}}$, la conductivité $\kappa$ s'exprime en $\mathrm{W\,m^{-1}\,K^{-1}}$ et a pour dimension $\mathsf{M\,L\,T^{-3}\,\Theta^{-1}}$.

### Q4
#### Solution

Notons $j_Q=\vec j_Q\cdot\hat e_z$. Il n'y a pas de flux par les faces latérales. La chaleur reçue est celle qui entre par la face $z$ moins celle qui sort par la face $z+dz$ :

$$\delta Q=\big[j_Q(z,t)-j_Q(z+dz,t)\big]S\,dt$$

Au premier ordre en $dz$,

$$\boxed{\delta Q=-\partial_z j_Q\,S\,dz\,dt}$$

### Q5
#### Solution

La tranche doit être **assez grande devant les échelles microscopiques** pour posséder une température locale et une capacité thermique bien définies, mais **assez petite devant l'échelle de variation des champs** pour permettre un bilan différentiel.

### Q6
#### Solution

La roche est fixe, supposée indéformable, sans source interne dans cette sous-partie. Le premier principe donne

$$dU=\delta Q=-\partial_z j_Q\,S\,dz\,dt$$

La tranche de masse $\rho_s S\,dz$ subit pendant $dt$ la variation de température $\partial_t T\,dt$. Ainsi,

$$\boxed{dU=\rho_s c_s S\,dz\,\partial_t T\,dt}$$

### Q7
#### Solution

L'identification des deux expressions de $dU$ donne $\rho_s c_s\partial_t T=-\partial_z j_Q$. En substituant la loi de Fourier, pour $\kappa$ uniforme,

$$\boxed{\partial_t T=D\,\partial_z^2 T}$$

La diffusivité thermique est $D=\kappa/(\rho_s c_s)$, de dimension $\mathsf{L^2\,T^{-1}}$ et d'unité $\mathrm{m^2\,s^{-1}}$.

### Q8
#### Solution

La partie réelle de la solution complexe décrit la réponse au forçage harmonique en régime établi. La substitution dans l'équation de diffusion donne $i\omega=-Dk^2$, soit la relation de dispersion

$$\boxed{k^2=-\frac{i\omega}{D}}$$

Posons $\delta_t=\sqrt{2D/\omega}$. Pour $k'>0$, la racine est $k=(1-i)/\delta_t$. Le nombre $k'=1/\delta_t$ fixe le retard de phase par unité de profondeur. Avec la convention de l'énoncé, l'amplitude varie comme $e^{k''z}$ : $k''=-1/\delta_t$ assure l'atténuation en profondeur. L'onde thermique réelle est

$$\boxed{T(z,t)=\theta_0+T_0e^{-z/\delta_t}\cos\!\left(\omega t-\frac z{\delta_t}\right)}$$

### Q9
#### Solution

Prenons pour critère une amplitude résiduelle égale à $1\,\%$ de l'amplitude de surface. Avec $\mathcal P_{\rm an}=365{,}25$ jours, on obtient

$$
\begin{aligned}
D&=\frac{\kappa}{\rho_s c_s}=1{,}33\times10^{-7}\,\mathrm{m^2\,s^{-1}},\\
\delta_{\rm an}&=\sqrt{\frac{D\mathcal P_{\rm an}}{\pi}}=1{,}16\,\mathrm m.
\end{aligned}
$$

Le seuil est défini par $e^{-z_e/\delta_{\rm an}}=0{,}01$, d'où

$$\boxed{z_e=\delta_{\rm an}\ln 100=5{,}33\,\mathrm m}$$

Un pourcentage de $\theta_0=0\,{}^\circ\mathrm C$ ne serait pas défini sur l'échelle Celsius. Si le pourcentage est rapporté à la **température absolue moyenne**, le seuil est plutôt un écart de $2{,}73\,\mathrm K$, et l'on trouve $z_e=1{,}50\,\mathrm m$ pour le choix $T_0=10\,\mathrm K$ de Q1.

Dans les deux cas, **les saisons ne modulent pratiquement pas la température de la roche sous les $1{,}70\,\mathrm{km}$ de couverture**. L'amortissement saisonnier n'explique pas la valeur moyenne de $30\,{}^\circ\mathrm C$.

### Q10
#### Solution

La longueur de pénétration varie comme la racine carrée de la période. Pour une période d'un jour, $\delta_{\rm jour}=6{,}05\,\mathrm{cm}$. Au seuil annuel de $5{,}33\,\mathrm m$, le rapport d'amplitudes quotidien vaut, avec les valeurs non arrondies,

$$e^{-z_e/\delta_{\rm jour}}=10^{-2\sqrt{365{,}25}}\simeq5{,}98\times10^{-39}$$

Les oscillations quotidiennes sont négligeables. À profondeur fixée, le gain $e^{-z\sqrt{\omega/(2D)}}$ décroît avec la fréquence : **le sol est un filtre passe-bas**.

### I.B. — Température d'origine géophysique

### Q11
#### Solution

Notons $j_z$ la composante verticale signée du flux. En régime stationnaire, les apports par conduction et la production interne se compensent :

$$0=\big[j_z(z)-j_z(z+dz)\big]S\,dt+P(z)S\,dz\,dt$$

Donc

$$\boxed{\frac{dj_z}{dz}=P_0e^{-z/H}}$$

Avec la loi de Fourier, cela équivaut à $-\kappa T''(z)=P(z)$. La condition au fond de la croûte est $j_z(L_c)=-j_m$.

### Q12
#### Solution

En intégrant de $z$ à $L_c$ avec cette condition,

$$j_z(z)=-j_m-P_0H\big(e^{-z/H}-e^{-L_c/H}\big)$$

Une seconde intégration, celle de $T'=-j_z/\kappa$ à partir de $T(0)=\theta_0$, donne le profil géothermique

$$\boxed{T_g(z)=\theta_0+\frac{j_m-P_0H e^{-L_c/H}}{\kappa}\,z+\frac{P_0H^2}{\kappa}\big(1-e^{-z/H}\big)}$$

Ici $P_0=P(0)$ et $P_0e^{-L_c/H}=P(L_c)$.

### Q13
#### Solution

Le flux sortant emporte la puissance fournie par le manteau et celle produite dans toute la croûte. Avec l'axe orienté vers le bas,

$$\boxed{\vec j_S=-\big[j_m+P_0H(1-e^{-L_c/H})\big]\hat e_z}$$

La composante $j_S$ est négative.

### Q14
#### Solution

Dans le coefficient de $z$, le rapport du terme correctif au terme mantellique est

$$\frac{P_0H e^{-L_c/H}}{j_m}=7{,}94\times10^{-3}$$

On peut donc écrire

$$T_g(z)\simeq\theta_0+\frac{j_m}{\kappa}z+\frac{P_0H^2}{\kappa}(1-e^{-z/H})$$

À $z=1{,}70\,\mathrm{km}$, cette expression donne **$32{,}9\,{}^\circ\mathrm C$** ($32{,}7\,{}^\circ\mathrm C$ sans simplification), proche des $30\,{}^\circ\mathrm C$ observés. D'après Q13,

$$\boxed{j_S=-59{,}7\,\mathrm{mW\,m^{-2}}}$$

En négligeant aussi $e^{-L_c/H}$ dans le flux, on obtient $-60{,}0\,\mathrm{mW\,m^{-2}}$.

### I.C. — Prise en compte du relief

### Q15
#### Solution

Sans source et en régime stationnaire, $\partial_x^2T+\partial_z^2T=0$. Posons $\mu=2\pi/\lambda$. Pour $T-T_s=X(x)Z(z)$, le mode de surface $X(x)=\cos(\mu x)$ impose $Z''-\mu^2 Z=0$. La solution croissante est exclue par la condition à l'infini ; le mode moyen, borné, est constant. Ainsi,

$$\boxed{T(x,z)=T_s+T_1\cos(\mu x)e^{-\mu z}}$$

La profondeur de pénétration $\delta_x=1/\mu$ vaut $1{,}59\,\mathrm{km}$. À $1{,}70\,\mathrm{km}$, le facteur d'atténuation vaut encore **$0{,}344$** : la variation spatiale ne peut pas être écartée comme la variation saisonnière.

### Q16
#### Solution

Le profil moyen satisfait l'équation avec source, tandis que la modulation de moyenne nulle satisfait l'équation de Laplace. Par superposition, dans l'approximation de croûte profonde pour la modulation,

$$\boxed{T(x,z)=T_s+T_g(z)-\theta_0+T_1\cos(\mu x)e^{-\mu z}}$$

Si l'on impose exactement un flux indépendant de $x$ en $z=L_c$, le facteur vertical de la modulation est $\cosh[\mu(L_c-z)]/\cosh(\mu L_c)$, de dérivée nulle au fond. Comme $\mu L_c=28{,}3$, il se confond à la profondeur du tunnel avec l'exponentielle retenue.

### Q17
#### Solution

Le développement à $x$ fixé donne

$$T(x,0)=T(x,h)-h\,\partial_zT(x,0)+O(h_0^2)$$

D'après Q16, $\partial_zT(x,0)=-j_S/\kappa-\mu T_1\cos(\mu x)$. La modulation induite est du premier ordre en $h_0$ ; dans le produit par $h$, seul le gradient moyen $-j_S/\kappa$ intervient donc au premier ordre. Comme $T(x,h)=\theta_0+\beta h$, la modulation équivalente en $z=0$ est $(\beta+j_S/\kappa)h(x)$. On obtient à cet ordre

$$\boxed{T(x,z)=\theta_0+c_1z+c_2(1-e^{-z/H})+c_3h_0\cos\!\left(\frac{2\pi x}{\lambda}\right)e^{-z/\delta}}$$

avec

$$
\begin{aligned}
c_1&=\frac{j_m-P_0He^{-L_c/H}}{\kappa}\simeq\frac{j_m}{\kappa},\\
c_2&=\frac{P_0H^2}{\kappa},\\
c_3&=\beta+\frac{j_S}{\kappa},\\
\delta&=\frac{\lambda}{2\pi}.
\end{aligned}
$$

## Partie II — Radioactivité $\alpha$ et effet tunnel

### II.A. — Le quanton libre

### Q18
#### Solution

Le postulat de Born, pour une fonction d'onde normalisée en dimension un, donne

$$\boxed{dP=|\Psi(x,t)|^2\,dx}$$

Une probabilité étant sans dimension, $\Psi$ a pour dimension $\mathsf{L^{-1/2}}$.

### Q19
#### Solution

L'intégrale de $|\Psi|^2$ sur l'axe vaut un : **il est certain de trouver la particule quelque part sur cet axe** lors d'une mesure de position. C'est la condition de normalisation.

### Q20
#### Solution

$\rho=|\Psi|^2$ est la densité linéique de probabilité de présence. Sa loi de conservation locale est

$$\boxed{\partial_t\rho+\vec\nabla\cdot\vec j=0}$$

En dimension un, la divergence se réduit à $\partial_x j_x$ : le courant sortant d'un intervalle diminue sa probabilité d'occupation.

### Q21
#### Solution

La particule est non relativiste lorsque sa vitesse caractéristique est très inférieure à $c$, soit $E_{\rm cin}\ll mc^2$. En séparant les variables dans l'équation de Schrödinger, la partie dépendant de $x$ et celle dépendant de $t$ sont égales à la constante d'énergie $E$. On obtient

$$\boxed{-\frac{\hbar^2}{2m}\varphi''(x)+V(x)\varphi(x)=E\varphi(x)}$$

Le facteur temporel vérifie $i\hbar f'=Ef$. À une constante absorbée dans $\varphi$ près,

$$\boxed{\Psi(x,t)=\varphi(x)e^{-iEt/\hbar}}$$

Le facteur temporel a un module unité : $dP=|\varphi(x)|^2dx$ ne dépend pas du temps.

### Q22
#### Solution

Pour $V=0$ et $E>0$, l'équation spatiale devient $\varphi''+k^2\varphi=0$, avec $k=\sqrt{2mE}/\hbar$. Sa solution générale est $\varphi=Ae^{ikx}+Be^{-ikx}$. Avec $\omega=E/\hbar$,

$$\boxed{\Psi(x,t)=Ae^{i(kx-\omega t)}+Be^{i(-kx-\omega t)}}$$

Les phases constantes se déplacent respectivement vers les $x$ croissants et décroissants.

### Q23
#### Solution

Pour chacune des composantes, $\vec k$ est dirigé dans le sens de propagation et de norme $2\pi/\lambda$. Puisque $p=\sqrt{2mE}$, l'impulsion associée vérifie la **relation de de Broglie** :

$$\boxed{\vec p=\hbar\vec k}$$

Les deux ondes de Q22 ont des impulsions opposées.

### II.B. — Effet tunnel

### Q24
#### Solution

Dans la barrière, l'énergie cinétique classique devrait valoir $E-V_0<0$, ce qui est impossible. **La particule est réfléchie en $x=0$ ; il n'y a pas de transmission classique.**

### Q25
#### Solution

Avec le même $k$ qu'en Q22, les solutions sont

$$
\begin{aligned}
\varphi_{\rm i}(x)&=Ae^{ikx}+Be^{-ikx},\\
\varphi_{\rm iii}(x)&=Fe^{ikx}.
\end{aligned}
$$

$A$ est l'amplitude incidente, $B$ l'amplitude réfléchie et $F$ l'amplitude transmise. **Il n'y a pas d'onde incidente venant de la droite.**

### Q26
#### Solution

Dans la région ii, $\varphi''-q^2\varphi=0$, avec $q=\sqrt{2m(V_0-E)}/\hbar$. Ainsi,

$$\boxed{\varphi_{\rm ii}(x)=C_+e^{qx}+C_-e^{-qx}}$$

La région étant de largeur finie, aucun des deux termes ne peut être éliminé par une condition à l'infini.

### Q27
#### Solution

Pour une discontinuité finie du potentiel et une masse constante, $\varphi$ et $\varphi'$ sont continues. Aux deux interfaces, cela donne

$$
\begin{aligned}
A+B&=C_++C_-,\\
ik(A-B)&=q(C_+-C_-),\\
C_+e^{qa}+C_-e^{-qa}&=Fe^{ika},\\
q(C_+e^{qa}-C_-e^{-qa})&=ikFe^{ika}.
\end{aligned}
$$

Il reste à **fixer l'amplitude incidente $A$** (ou le courant incident et une convention de phase). C'est la normalisation de l'état de diffusion ; une onde plane stationnaire sur tout l'axe n'est pas normalisable à un par intégration de $|\Psi|^2$.

### Q28
#### Solution

L'équation (1) s'écrit $j_x=(\hbar/m)\operatorname{Im}(\varphi^*\varphi')$. Les termes croisés de $\varphi_{\rm i}^*\varphi_{\rm i}'$ sont réels. Il vient

$$
\begin{aligned}
\vec j_{\rm i}&=\frac{\hbar k}{m}(|A|^2-|B|^2)\hat u_x,\\
\vec j_{\rm iii}&=\frac{\hbar k}{m}|F|^2\hat u_x.
\end{aligned}
$$

Le premier est la somme algébrique du courant incident et du courant réfléchi, le second est le courant transmis. En rapportant les modules des courants réfléchi et transmis au courant incident,

$$
\begin{aligned}
R&=\left|\frac BA\right|^2,\\
T&=\left|\frac FA\right|^2.
\end{aligned}
$$

La conservation du courant en régime stationnaire impose **$R+T=1$**.

### Q29
#### Solution

Pour $V_0=2E$, la formule fournie se réduit à $T=1/\cosh^2(qa)$. Avec la valeur de $\hbar$ du sujet et $1\,\mathrm{eV}=1{,}61\times10^{-19}\,\mathrm J$, on a $q=5{,}16\times10^9\,\mathrm{m^{-1}}$.

| $a$ (nm) | $qa$ | $T$ |
|---:|---:|---:|
| $0{,}50$ | $2{,}58$ | $2{,}27\times10^{-2}$ |
| $1{,}00$ | $5{,}16$ | $1{,}32\times10^{-4}$ |
| $2{,}00$ | $10{,}3$ | $4{,}38\times10^{-9}$ |

Une barrière est épaisse si $qa\gg1$. Alors $\sinh(qa)\simeq e^{qa}/2$ et

$$\boxed{T\simeq T_0(E,V_0)e^{-2qa}}$$

Avec $u=E/V_0$, le préfacteur $T_0=16u(1-u)$ croît de zéro à $4$ pour $0<u\leq1/2$, puis décroît jusqu'à zéro pour $u\to1$. À énergie fixée dans l'intervalle ouvert, $\ln T_0$ est constant et, pour $2qa\gg|\ln T_0|$,

$$\boxed{\ln T\simeq-2qa}$$

Cette approximation logarithmique n'est pas uniforme aux extrémités de l'intervalle d'énergie.

### II.C. — Radioactivité $\alpha$

### Q30
#### Solution

Les charges qui se repoussent sont $2e$ et $(Z-2)e$, donc $K=2(Z-2)e^2$. Posons $\mathcal C=K/(4\pi\varepsilon_0)$, de sorte que $V(x)=\mathcal C/x$ à l'extérieur. Pour l'uranium,

$$
\begin{aligned}
\mathcal C&=4{,}19\times10^{-26}\,\mathrm{J\,m},\\
V_0&=\frac{\mathcal C}{x_0}=74{,}4\,\mathrm{MeV},\\
x_m&=\frac{\mathcal C}{E}=6{,}51\times10^{-14}\,\mathrm m.
\end{aligned}
$$

La largeur interdite $x_m-x_0$ vaut **$6{,}16\times10^{-14}\,\mathrm m$**, soit environ $62\,\mathrm{fm}$. Sur le seul intervalle $[x_0,x_m/2]$, on a $V\geq2E$, donc $q\geq\sqrt{2m_\alpha E}/\hbar$. Le produit de cette borne par $x_m/2-x_0$ vaut $25{,}6\gg1$. **La barrière est épaisse dans son ensemble**, même si $q$ s'annule en $x_m$.

### Q31
#### Solution

À l'approximation exponentielle, notons $T(x)$ la transmission cumulée depuis $x_0$. Avec $q(x)=\sqrt{2m_\alpha[V(x)-E]}/\hbar$, la tranche suivante apporte le facteur

$$T(x+dx)\simeq T(x)e^{-2q(x)dx}$$

Le développement pour $q(x)dx\ll1$ donne $dT/T\simeq-2q(x)dx$. En partant d'un facteur cumulé unité et en négligeant les préfacteurs,

$$\boxed{\ln T\simeq-\frac{2}{\hbar}\int_{x_0}^{x_m}\sqrt{2m_\alpha\left(\frac{K}{4\pi\varepsilon_0x}-E\right)}\,dx}$$

Ce raisonnement additionne les exposants d'atténuation. Il ne s'agit pas d'appliquer littéralement la condition de barrière épaisse à chaque tranche infinitésimale.

### Q32
#### Solution

Comme $\mathcal C=Ex_m$, on peut sortir $\sqrt{2m_\alpha E}$ de l'intégrale. Avec l'approximation admise pour $x_0/x_m\ll1$,

$$\ln T\simeq-\frac{2\sqrt{2m_\alpha E}}{\hbar}x_m\left(\frac{\pi}{2}-2\sqrt{\frac{x_0}{x_m}}\right)$$

En substituant $x_m=\mathcal C/E$, il vient la loi de Gamow-Condon-Gurney

$$\boxed{\ln T\simeq a-\frac{b}{\sqrt E}}$$

où

$$
\begin{aligned}
a&=\frac{4\sqrt{2m_\alpha\mathcal C x_0}}{\hbar},\\
b&=\frac{\pi\mathcal C\sqrt{2m_\alpha}}{\hbar}.
\end{aligned}
$$

### Q33
#### Solution

Deux rencontres successives avec la barrière sont séparées par un parcours d'environ $2x_0$. Avec $v\simeq\sqrt{2E/m_\alpha}$,

$$
\begin{aligned}
t_m&\simeq2x_0\sqrt{\frac{m_\alpha}{2E}},\\
\nu&=\frac{1}{t_m}\simeq\frac{1}{2x_0}\sqrt{\frac{2E}{m_\alpha}}.
\end{aligned}
$$

Pour les données de l'uranium, $t_m\simeq5{,}03\times10^{-22}\,\mathrm s$ et $\nu\simeq1{,}99\times10^{21}\,\mathrm{s^{-1}}$. À chaque tentative la transmission, de probabilité $T$, est très rare. Le taux d'émission est $\Gamma\simeq T/t_m$. Pour un noyau non encore désintégré, **$dp=\Gamma\,dt$**. La probabilité de survie depuis l'instant initial est $e^{-\Gamma t}$, d'où

$$\boxed{\tau_{1/2}\simeq\frac{t_m\ln2}{T}}$$

En exprimant les temps en secondes, on en déduit

$$\boxed{\ln\!\left(\frac{\tau_{1/2}}{1\,\mathrm s}\right)\simeq\ln\!\left(\frac{t_m\ln2}{1\,\mathrm s}\right)-a+\frac{b}{\sqrt E}}$$

À $t_m$ et paramètres nucléaires peu variables dans une famille, c'est la loi affine de Geiger-Nuttall.

### Q34
#### Solution

La figure 7 utilise $X=(E/(1\,\mathrm{MeV}))^{-1/2}$ et le logarithme décimal de la demi-vie en secondes. À $Z$ donné, la loi prévoit **une droite croissante**, de pente $b/(\sqrt{1\,\mathrm{MeV}}\ln10)$. Les points forment effectivement des suites approximativement alignées par élément : plus l'énergie émise est grande, plus la demi-vie est courte. Les droites ne sont pas universelles : $b$ est proportionnel à $Z-2$, et $a$ dépend aussi de $x_0$.

L'accord porte surtout sur la dépendance énergétique. Par exemple, pour les paramètres d'uranium du sujet, la pente calculée vaut environ $156$ ; mais à $4{,}00\,\mathrm{MeV}$, le modèle avec $x_0=3{,}50\,\mathrm{fm}$ donne $\log_{10}(\tau_{1/2}/(1\,\mathrm s))\simeq33{,}6$, au-dessus même de l'échelle de la figure. Il ne fournit donc pas ici une prédiction précise de la demi-vie absolue.

## Bilan

La diffusion éteint les variations saisonnières en quelques mètres, tandis que le bilan stationnaire des flux mantellique et radiogénique rend compte d'une température de l'ordre de $30\,{}^\circ\mathrm C$. En mécanique quantique, le courant transmis par une barrière épaisse dépend exponentiellement de la largeur interdite pondérée par $q(x)$. Pour une barrière coulombienne, cette dépendance explique l'alignement par famille des logarithmes de demi-vie en fonction de $E^{-1/2}$.
