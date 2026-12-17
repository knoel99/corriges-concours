# Mines-Ponts PSI — Physique 1 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L'épreuve, d'une durée de 3 h sans calculatrice, porte sur l'interaction d'une impulsion laser intense avec la matière. Les 21 questions étudient successivement la recombinaison d'un électron dans un gaz, les oscillations de surface d'un miroir plasma et l'effet de l'expansion d'une feuille mince sur le spectre émis. On note $A=e^2/(4\pi\varepsilon_0)$ et on prend l'énergie potentielle coulombienne nulle à l'infini.

## Partie I — Génération d'harmoniques dans les gaz

**I.A. — Champ laser et champ coulombien**

### Q1
#### Solution

Le proton exerce sur l'électron la force attractive
$$\boxed{\vec F=-A\frac{\vec r}{r^3}}$$
Elle est centrale : elle est radiale et sa norme ne dépend que de $r$. La relation $F_r=-\mathrm dW_p/\mathrm dr$ donne, avec la référence annoncée,
$$\boxed{W_p(r)=-\frac{A}{r}}$$

### Q2
#### Solution

L'équation radiale du mouvement circulaire donne $mv^2=A/r$. L'énergie cinétique vaut donc $A/(2r)$ et l'énergie mécanique est
$$\boxed{W_m(r)=-\frac{e^2}{8\pi\varepsilon_0 r}}$$

En élevant $mrv=n\hbar$ au carré, on obtient $mAr=n^2\hbar^2$. Ainsi $r=a_0n^2$, avec
$$\begin{aligned}
a_0&=\frac{\hbar^2}{mA}\\
&=\boxed{\frac{\varepsilon_0 h^2}{\pi m e^2}}
\end{aligned}$$

L'énergie est la plus basse pour **$n=1$**. Avec $a_0\simeq 5\times10^{-11}\ \mathrm m$, on trouve
$$\boxed{-W_0=-\frac{A}{2a_0}\simeq-14\ \mathrm{eV}}$$

### Q3
#### Solution

Le champ du proton au rayon fondamental et la puissance de l'impulsion pendant sa durée $T$ sont
$$\begin{aligned}
E_c&=\frac{e}{4\pi\varepsilon_0a_0^2}\simeq 5{,}7\times10^{11}\ \mathrm{V\,m^{-1}},\\
P&=\frac{W_T}{T}\simeq 2{,}0\times10^{13}\left(\frac{W_T}{1\ \mathrm J}\right)\mathrm W .
\end{aligned}$$

Le disque éclairé étant uniforme, $P=\pi R^2\varepsilon_0 c E_0^2/2$. À la lentille, $R=D/2$. Au foyer, les deux expressions de $\tan\alpha$ donnent $R_0\simeq 2\lambda_0 f'/(\pi D)$. Il vient
$$\boxed{E_\ell=\sqrt{\frac{8P}{\pi\varepsilon_0 cD^2}}}$$
$$\boxed{E_f=\frac{1}{R_0}\sqrt{\frac{2P}{\pi\varepsilon_0 c}}\simeq\frac{\pi D}{2\lambda_0 f'}\sqrt{\frac{2P}{\pi\varepsilon_0 c}}}$$

Les valeurs de $W_T$, $D$ et $f'$ du tableau ne sont pas lisibles dans l'extrait ; la puissance en watts ne peut pas être précisée davantage. On peut néanmoins faire la comparaison demandée **indépendamment du tableau** : l'énergie moyenne d'oscillation $U_p\simeq60\ \mathrm{eV}$ donnée en Q9 implique
$$\begin{aligned}
E_f&=\frac{2\omega_0}{e}\sqrt{mU_p}\\
&\simeq8{,}7\times10^{10}\ \mathrm{V\,m^{-1}} .
\end{aligned}$$
Ainsi **$E_f/E_c\simeq0{,}15$** : le champ focalisé est inférieur au champ atomique, mais assez intense pour déformer sensiblement le puits coulombien.

**I.B. — Un mécanisme en trois étapes**

### Q4
#### Solution

Dans le modèle du mouvement sur l'axe $Ox$, on a exactement $z=0$. Même si l'on tient compte de l'étendue de l'atome, la variation de phase est de l'ordre de $2\pi a_0/\lambda_0\simeq4\times10^{-4}$ rad. **Le champ est spatialement uniforme à l'échelle de l'atome.**

### Q5
#### Solution

La distance au proton est $|x|$, donc
$$\boxed{W_p(x)=-\frac{A}{|x|}}$$
Le puits est pair, tend vers $-\infty$ de part et d'autre de l'origine et tend vers zéro par valeurs négatives à grande distance. C'est l'allure de ii.a.

### Q6
#### Solution

La force de Lorentz due au laser et la relation de structure dans le vide sont
$$\begin{aligned}
\vec F_{\rm las}&=-e\bigl(\vec E+\vec v\times\vec B\bigr),\\
\vec B&=\frac{\hat u_z\times\vec E}{c}.
\end{aligned}$$
Le rapport des normes des termes magnétique et électrique est au plus $v/c$. Pour $v\ll c$, dans l'approximation spatiale de Q4, la force dérive **à chaque instant fixé** d'un potentiel. En choisissant le potentiel laser nul en $x=0$ :
$$\boxed{W_{p,\rm las}(x,t)=eE_f x\cos(\omega_0t)}$$
$$\boxed{W_{p,\rm tot}(x,t)=-\frac{A}{|x|}+eE_f x\cos(\omega_0t)}$$
Il n'y a pas conservation de l'énergie mécanique dans ce potentiel dépendant du temps. Pour la sortie du côté $x_0>0$ en ii.b, le potentiel est abaissé à droite : **le champ est dirigé vers les $x<0$**.

### Q7
#### Solution

Notons $E=E_f\cos(\omega_0t)$. Du côté de la sortie, $x$ est de signe opposé à $E$. En fonction de $s=|x|$, le potentiel vaut $-A/s-e|E|s$. Sa dérivée s'annule pour $s^2=A/(e|E|)$ et sa dérivée seconde est négative. Le sommet de la barrière est donc caractérisé par
$$\begin{aligned}
\tilde x_0&=-\operatorname{sgn}(E)\sqrt{\frac{A}{e|E|}},\\
W_{p,\rm tot}(\tilde x_0,t)&=-2\sqrt{Ae|E|}.
\end{aligned}$$

Ce sommet est au plus bas pour $|E|=E_f$, soit **deux fois par période**, aux instants $t=j\pi/\omega_0$, avec alternance du côté de sortie. Au seuil de suppression de la barrière, le sommet atteint le niveau $-W_0$ :
$$\boxed{E_{f,i}=\frac{W_0^2}{4Ae}=\frac{E_c}{16}\simeq3{,}5\times10^{10}\ \mathrm{V\,m^{-1}}}$$
À ce seuil, $|\tilde x_0|=4a_0$. La valeur de $E_f$ déduite en Q3 dépasse $E_{f,i}$ : **l'ionisation est possible même sans invoquer l'effet tunnel**.

### Q8
#### Solution

Posons $b=eE_f/(m\omega_0^2)$. De $m\ddot x=-eE_f\cos(\omega_0t)$, avec $\dot x(t_i)=0$ et $x(t_i)=x_0$, il vient
$$\boxed{\dot x(t)=b\omega_0\bigl[\sin(\omega_0t_i)-\sin(\omega_0t)\bigr]}$$
$$\boxed{x(t)=x_0+b\bigl[\cos(\omega_0t)-\cos(\omega_0t_i)+\omega_0(t-t_i)\sin(\omega_0t_i)\bigr]}$$
On peut négliger $x_0$ devant l'excursion caractéristique si **$|x_0|\ll b$**. Ici $b\simeq2{,}8\ \mathrm{nm}$, contre environ $0{,}2\ \mathrm{nm}$ pour la distance du sommet au noyau au seuil.

### Q9
#### Solution

À un instant de retour $t_r>t_i$ satisfaisant $x(t_r)=0$, l'énergie cinétique est
$$\boxed{W_c(t_r)=\frac{e^2E_f^2}{2m\omega_0^2}\bigl[\sin(\omega_0t_r)-\sin(\omega_0t_i)\bigr]^2}$$

L'énergie cinétique moyenne de la **part oscillante** de la vitesse sur un cycle est
$$\boxed{U_p=\frac{e^2E_f^2}{4m\omega_0^2}}$$
C'est la moyenne $\langle W_c\rangle$ utilisée dans la loi de coupure de l'énoncé. Pour la vitesse complète à $t_i$ fixé, la moyenne sur un cycle de vol libre vaut en toute rigueur $U_p[1+2\sin^2(\omega_0t_i)]$ ; elle se réduit à $U_p$ pour une libération à un extremum du champ.

Le photon emporte l'énergie cinétique de retour **et** l'énergie de liaison. Avec la loi admise :
$$\begin{aligned}
h\nu_{\max}&=W_0+3{,}2\,U_p\\
&\simeq 2{,}1\times10^2\ \mathrm{eV}.
\end{aligned}$$
Ainsi $\nu_{\max}\simeq5{,}0\times10^{16}\ \mathrm{Hz}$. Pour une largeur de bande de cet ordre, la durée estimée est
$$\boxed{\delta T\sim\frac{1}{\nu_{\max}}\sim 2\times10^{-17}\ \mathrm s\ \text{, soit environ }20\ \mathrm{as}}$$

### Q10
#### Solution

Tout signal $T_0$-périodique se décompose en composantes de Fourier de pulsations $n\omega_0$. Le retard et la superposition agissent linéairement sur chacune. Pour une composante cosinusoïdale, les deux signaux à la distance $x$ sont, à un facteur de propagation commun près,
$$\begin{aligned}
s_+(x,t)&=S_0\cos\bigl[\omega(t-x/c)\bigr],\\
s_-(x,t)&=-S_0\cos\bigl[\omega(t-x/c-T_0/2)\bigr].
\end{aligned}$$

L'amplitude résultante vaut $2|S_0\sin(\omega T_0/4)|$. Elle est maximale pour
$$\boxed{\omega=(2p+1)\omega_0,\qquad p=0,1,2,\ldots}$$
Les ordres pairs sont annulés. Le train présente donc un **peigne d'harmoniques impaires**, espacées de $2\omega_0$, dont la coupure est d'ordre $\nu_{\max}/\nu_0\simeq1{,}3\times10^2$ en rang harmonique.

## Partie II — Génération d'harmoniques sur un miroir plasma

**II.A. — Pulsation propre**

### Q11
#### Solution

Pour un petit déplacement $X>0$ du nuage électronique, le profil est formé de deux créneaux :
$$\rho(x)=
\begin{cases}
+ne & -L/2<x<-L/2+X,\\
-ne & L/2<x<L/2+X,\\
0 & \text{ailleurs}.
\end{cases}$$
Le champ est normal aux couches. En l'absence de champ extérieur, il est nul à gauche de la lame. L'intégration de $\partial_x E_x=\rho/\varepsilon_0$ à travers la couche positive donne, dans toute la zone de recouvrement neutre,
$$\boxed{\vec E=\frac{neX}{\varepsilon_0}\hat u_x}$$
Cette expression reste valable pour $X<0$ par symétrie. Pour l'électron central, $m\ddot X=-eE_x$. On obtient $\ddot X+\omega_p^2 X=0$, avec
$$\boxed{\omega_p=\sqrt{\frac{ne^2}{m\varepsilon_0}}}$$

**II.B. — Propagation dans un plasma homogène**

### Q12
#### Solution

Pour les champs réels, les équations de Maxwell s'écrivent
$$\begin{aligned}
\nabla\cdot\vec E&=\rho/\varepsilon_0,\\
\nabla\cdot\vec B&=0,\\
\nabla\times\vec E&=-\partial_t\vec B,\\
\nabla\times\vec B&=\mu_0\vec j+c^{-2}\partial_t\vec E .
\end{aligned}$$

Dans le plasma froid sans collisions, les ions étant fixes, $m\partial_t\vec v=-e\vec E$ au premier ordre. Comme $\vec j=-ne\vec v$, on a $\partial_t\vec j=\varepsilon_0\omega_p^2\vec E$. Avec la convention temporelle en $\exp(i\omega t)$ :
$$\boxed{\underline{\sigma}=\frac{ne^2}{i m\omega}=-i\frac{\varepsilon_0\omega_p^2}{\omega}}$$

Dans la zone neutre, le double rotationnel de $\vec E$ vaut $-\Delta\vec E$. Maxwell-Faraday et Maxwell-Ampère donnent alors
$$\boxed{\partial_t^2\vec E-c^2\Delta\vec E+\omega_p^2\vec E=0}$$
La substitution de l'onde plane donne
$$\boxed{\omega^2=\omega_p^2+c^2 k^2}$$

La densité de coupure est
$$\boxed{n_c=\frac{m\varepsilon_0\omega^2}{e^2}}$$
À $n=n_c$, $k=0$. Pour $n>n_c$, le champ transmis est **évanescent** ; l'onde incidente est réfléchie par un plasma semi-infini non dissipatif.

### Q13
#### Solution

En incidence normale, le point de retournement vérifie $n_e(x_c)=n_c$. Dans la rampe exponentielle,
$$\boxed{x_c=L\ln\!\left(\frac{n_c}{n_{\max}}\right)}$$
Cette abscisse appartient à la rampe si $n_{\max}e^{-3}\le n_c<n_{\max}$. Si $n_c<n_{\max}e^{-3}$, le saut de densité en **$x=-3L$** suffit déjà à interdire la propagation : il y a réflexion à l'entrée, sans point de retournement dans la rampe.

### Q14
#### Solution

Le milieu étant invariant par translation selon $y$, la phase tangentielle est conservée. Ainsi $k_y=(\omega/c)\sin\beta$ garde sa valeur incidente. La dispersion locale donne
$$k_x^2=\frac{\omega^2}{c^2}\left(\cos^2\beta-\frac{n_e(x)}{n_c}\right).$$
Le retournement a lieu pour $k_x=0$, soit $n_e(x_r)=n_c\cos^2\beta$. Lorsque les deux retournements sont dans la rampe,
$$\boxed{x_r=x_c+2L\ln(\cos\beta)}$$
La réflexion oblique se fait à plus faible densité et **moins profondément** qu'en incidence normale. Si l'abscisse calculée est inférieure à $-3L$, la réflexion se produit dès l'entrée en $-3L$.

**II.C. — Excitation d'ondes plasma à la surface**

### Q15
#### Solution

Le paquet parcourt la distance $x+3L$ depuis l'origine des temps. Il passe en $x$ à l'instant
$$\boxed{t_0(x)=\frac{x+3L}{v}}$$
La phase locale est nulle au passage, puis croît à la vitesse $\omega_p(x)$. Dans la rampe, pour $t>t_0(x)$ :
$$\begin{aligned}
\phi(x,t)&=\omega_p(x)[t-t_0(x)]\\
&=\boxed{\omega_{\max}e^{x/(2L)}\left(t-\frac{x+3L}{v}\right)} .
\end{aligned}$$
Le facteur $1/(2L)$ dans l'exponentielle vient de $\omega_p\propto\sqrt{n_e}$.

### Q16
#### Solution

En dérivant à $t$ fixé dans la zone hétérogène, on obtient
$$k_{p,x}=\omega_p(x)\left[\frac{1}{v}-\frac{t-t_0(x)}{2L}\right].$$
L'émission est possible pour
$$\boxed{t-t_0(x)=\frac{2L}{v}}$$
Ce retard est positif pour un paquet entrant. Pour un paquet se déplaçant vers les $x<0$, il faut remplacer $v$ par sa vitesse algébrique négative : l'annulation de $k_{p,x}$ demanderait alors un instant **antérieur à l'excitation**, ce qui est impossible.

### Q17
#### Solution

Orientons $y$ dans le sens de la projection tangentielle du rayon incident. À l'entrée $x=-3L$, la différence des temps d'arrivée en $M(-3L,y)$ et $M_0(-3L,0)$ est la projection de $\overrightarrow{M_0M}$ sur la direction incidente divisée par $c$, soit $y\sin\beta/c$. Le paquet passe donc en $(x,y)$ à l'instant
$$\boxed{t_0(x,y)=\frac{y\sin\beta}{c}+\frac{x+3L}{v}}$$

La phase vaut $\omega_p(x)[t-t_0(x,y)]$. À $y$ fixé, la condition de Q16 est inchangée. À l'instant $t$, le lieu des émissions est donc la portion de droite
$$\boxed{x+\frac{v}{c}\sin\beta\,y=vt-5L,\qquad -3L\le x<0}$$
Elle est parallèle à la nappe d'électrons, en arrière de celle-ci de $2L$ selon $x$.

Les oscillations sont excitées **dans le sillage** du paquet. À une même profondeur, le retard d'émission entre deux points séparés de $\mathrm dy$ vaut $\sin\beta\,\mathrm dy/c$. Dans la direction spéculaire, il est compensé par la différence de trajet jusqu'à l'observateur : les émissions s'y ajoutent **de façon cohérente**.

Le mécanisme se répète une fois par cycle optique. Le spectre contient des **harmoniques entières de $\omega_0$, paires comme impaires permises**, jusqu'à une coupure fixée par la plus grande pulsation plasma locale :
$$\boxed{\omega_{\rm coup}\simeq\omega_{\max}}$$

## Partie III — Interaction d'une impulsion avec une feuille mince

### Q18
#### Solution

À densité donnée, si l'énergie d'agitation $k_B\theta_e$ est grande devant l'énergie coulombienne typique entre particules voisines, les interactions contribuent peu à l'énergie interne : l'approximation du gaz parfait est justifiée.

On modélise l'expansion comme une détente libre, sans échange thermique ni nouvel apport laser. Le travail contre la pression extérieure est nul dans le vide. Entre états sans variation appréciable d'énergie cinétique macroscopique, le premier principe donne $\Delta U=0$. À nombre de particules fixé, l'énergie interne du gaz parfait ne dépend que de la température. Ainsi, **dans ce modèle, la température reste inchangée lors de la détente**.

### Q19
#### Solution

Par unité de surface, le nombre initial d'électrons vaut $n_{0,\max}\delta$. Après expansion, chaque queue exponentielle contribue pour $n_{L,\max}L$ et le plateau pour $n_{L,\max}\delta$. La conservation du nombre d'électrons donne
$$\boxed{n_{L,\max}=n_{0,\max}\frac{\delta}{\delta+2L}}$$
La pulsation plasma étant proportionnelle à la racine carrée de la densité,
$$\boxed{\omega_{L,\max}=\frac{\omega_{0,\max}}{\sqrt{1+2L/\delta}}}$$

### Q20
#### Solution

Dans le premier modèle, $L=T\sqrt{Zk_B\theta_e/m_i}$ est indépendant de $\delta$. Notons $H_\delta=\omega_{L,\max}/\omega_0$ le rang de coupure continu, estimé par le dernier rang observé. L'inversion de Q19 donne
$$\boxed{L=\frac{\delta}{2}\left[\left(\frac{18{,}7}{H_\delta}\right)^2-1\right]}$$
Avec les données du carbone et $T=50\ \mathrm{fs}$ :
$$\boxed{\theta_e=\frac{m_i}{Zk_B}\left(\frac{L}{T}\right)^2\simeq9{,}5\times10^4\left(\frac{L}{1\ \mathrm{nm}}\right)^2\mathrm K}$$

Les pics de iv.b ne sont pas reproduits dans l'extrait. On peut donner une **échelle conditionnelle** sans attribuer de pic à une feuille : si les cinq derniers rangs sont distincts, visibles dans la plage graduée de 12 à 19 et atteignent la coupure entière du modèle, le plus petit est compris entre 12 et 14, puisque le plus grand est au plus 18. Pour $\delta=10\ \mathrm{nm}$, cela donne $12\le H_\delta<15$, soit $L$ d'environ 3 à 7 nm et **$\theta_e$ de l'ordre de $10^6\ \mathrm K$**. Sans lecture des pics, cette estimation ne peut pas être confirmée.

### Q21
#### Solution

À surface éclairée fixée, le nombre d'électrons est proportionnel à $\delta$. La constance de leur énergie cinétique totale, proportionnelle à $N k_B\theta_e$, impose
$$\boxed{\theta_e(\delta)=\theta_e(\delta_0)\frac{\delta_0}{\delta}}$$
Il en résulte $L(\delta)=L_0\sqrt{\delta_0/\delta}$, puis
$$\boxed{\omega_{L,\max}=\frac{\omega_{0,\max}}{\sqrt{1+\dfrac{2L_0}{\delta_0}\left(\dfrac{\delta_0}{\delta}\right)^{3/2}}}}$$

Les deux modèles prédisent une coupure croissante avec $\delta$, comme l'indique le document. À même $L_0$ pour la feuille de 100 nm, **le second prédit une coupure plus basse pour les feuilles plus minces**. Pour trancher, on déduit de chaque coupure une longueur $L$ par Q20 : c'est $L$ qui doit être constant dans le premier modèle, et $L\sqrt{\delta}$ dans le second. La tendance seule, sans les derniers rangs par épaisseur, ne permet pas de retenir l'un des deux.

## Bilan

Dans le gaz, la coupure vient de l'énergie de retour de l'électron ; l'opposition des émissions séparées d'une demi-période élimine les harmoniques paires. Sur le miroir, l'émission est synchronisée par les paquets d'électrons et sa coupure mesure la densité électronique maximale. L'expansion d'une feuille mince diminue cette densité sans changer le nombre d'électrons par unité de surface : c'est ce qui relie le spectre mesuré à la longueur d'expansion, puis à la température.
