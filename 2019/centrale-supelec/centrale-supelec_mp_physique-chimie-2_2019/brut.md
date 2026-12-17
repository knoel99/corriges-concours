# Centrale-Supélec MP — Physique-chimie 2 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L'épreuve dure 4 heures, calculatrice autorisée. Ses deux parties sont indépendantes. La première (Q1 à Q27) explique le contraste d'une empreinte digitale en distinguant formation de l'image et éclairage du doigt. La seconde (Q28 à Q44) relie l'émission alpha à une production de chaleur, étudie la température d'un colis de déchets vitrifiés, puis le contrôle du dioxygène lors de la fabrication du verre.

## Partie I — Capture d’empreintes digitales par réflexion totale frustrée

### I.A — Optique géométrique

### I.A.1) Conception du système optique

### Q1
#### Solution

Orientons l'axe du verre vers l'air. Un rayon issu de $A$ atteint le dioptre en $I$, à la hauteur $h=HI$. Le prolongement du rayon réfracté passe par $A_1$. Dans les conditions de Gauss, l'angle d'incidence vaut approximativement $h/AH$ et l'angle de réfraction $h/A_1H$, les distances étant ici positives. La loi de Snell-Descartes donne donc $nh/AH=h/A_1H$. En distances algébriques :

$$\boxed{\overline{HA_1}=\frac{\overline{HA}}{n}}$$

L'image du dioptre est virtuelle, du côté du verre.

### Q2
#### Solution

La relation de Chasles donne $p'-p=D_1$, tandis que $p'=\gamma p$. Il vient

$$
\begin{aligned}
p&=\frac{D_1}{\gamma-1},\\
p'&=\frac{\gamma D_1}{\gamma-1}.
\end{aligned}
$$

Par conjugaison de Descartes, $1/f'=(p-p')/(pp')$. Ainsi

$$\boxed{f'=-\frac{\gamma D_1}{(1-\gamma)^2}}$$

### Q3
#### Solution

Posons $g=-\gamma>0$. Alors

$$\frac{D_1}{f'}=2+g+\frac1g.$$

Comme $(g-1)^2/g\geq 0$, ce rapport vaut au moins 4. Pour la lentille convergente :

$$\boxed{0<f'\leq \frac{D_1}{4}}$$

L'égalité correspond à $\gamma=-1$, la lentille étant à mi-distance de l'objet et de l'écran.

### Q4
#### Solution

Avec $AH=L$, le dioptre déplace l'objet apparent vers la droite de $L(1-1/n)$. On obtient $D_1=D-L(1-1/n)=9\,\mathrm{cm}$. Pour $\gamma=-2$, les résultats de Q2 donnent $p=-3\,\mathrm{cm}$ et

$$
\begin{aligned}
\boxed{p'=6\,\mathrm{cm}}&\qquad\text{devant l'écran},\\
\boxed{f'=2\,\mathrm{cm}}&\qquad\text{pour la focale}.
\end{aligned}
$$

### Q5
#### Solution

À $D_1$ fixé, $f'=D_1g/(1+g)^2$ décroît avec $g$ sur la branche agrandissante $g>1$. Il faut donc **diminuer la focale et rapprocher la lentille de l'objet apparent**. Dans le montage, la lentille doit rester hors du prisme : $|p|=D_1/(1+g)$ ne peut être inférieur à $A_1H=L/n$. Avec les dimensions précédentes, cela impose déjà $g\leq 3{,}5$. La taille du CCD limite aussi le champ objet que l'on peut reproduire en entier.

### I.A.2) Résolution de l’image

### Q6
#### Solution

Le pas des crêtes sur le CCD est $a'=|\gamma|a=200\,\mu\mathrm m$. Un pixel ne doit pas couvrir toute une période ; pour échantillonner l'alternance crête-creux, il faut viser au moins deux pixels par période :

$$\boxed{l_c\leq\frac{|\gamma|a}{2}=100\,\mu\mathrm m}$$

Il est préférable de rester en dessous de cette limite : **$50\,\mu\mathrm m$**, par exemple, donne quatre pixels par période.

### Q7
#### Solution

Le creux, plus éloigné de la lentille que les crêtes, a pour abscisse objet $p-e$. En différentiant la conjugaison à focale fixée, on obtient $\mathrm dp'/\mathrm dp=p'^2/p^2$. Au premier ordre, son image se forme en avant du CCD, à la distance $e'\simeq\gamma^2 e$ de celui-ci.

Par similitude des sections du cône de rayons de sommet $M'_2$, $\phi/d=e'/(p'-e')$. Au premier ordre en $e/|p|$ :

$$\boxed{\phi\simeq\frac{d\gamma^2 e}{p'}=\gamma d\,\frac e p}$$

Cette expression est positive puisque $\gamma$ et $p$ sont négatifs.

### Q8
#### Solution

Il faudrait $\phi>M'_1M'_3=|\gamma|a$, soit, d'après Q7,

$$\boxed{\frac d{|p|}>\frac ae\simeq 3{,}3}$$

Avec $|p|=3\,\mathrm{cm}$, cela demande $d>10\,\mathrm{cm}$. Or le demi-angle d'ouverture côté objet a pour tangente $d/(2|p|)$, qui dépasserait $1{,}6$ au lieu d'être petite devant 1. **Cette sélection par défocalisation est incompatible avec les conditions de Gauss.**

### I.A.3) Réflexion totale

### Q9
#### Solution

Au point d'incidence, le rayon incident et la normale locale définissent le plan d'incidence, en incidence non normale. Les rayons réfléchi et réfracté, quand ils existent, appartiennent à ce plan. En prenant les angles positifs par rapport à la normale appropriée :

- le rayon réfléchi reste dans le milieu incident et est symétrique du rayon incident par rapport à la normale : **$i'_1=i_1$** ;
- le rayon réfracté entre dans le second milieu, avec le même sens tangentiel de propagation que le rayon incident : **$n_1\sin i_1=n_2\sin i_2$**.

En incidence normale, les rayons sont sur la normale.

### Q10
#### Solution

À un dioptre isolé entre deux milieux transparents, il y a réflexion totale lorsqu'il n'existe pas de rayon réfracté propagatif dans le second milieu et que toute la puissance incidente est réfléchie. La loi de la réfraction exigerait alors $\sin i_2>1$. Les conditions sont

$$\boxed{n_1>n_2\quad\text{et}\quad i_1>\arcsin(n_2/n_1)}$$

À l'angle critique lui-même, la réfraction est rasante.

### Q11
#### Solution

Pour le rayon entrant normalement par une petite face, l'incidence sur l'hypoténuse est de $45^\circ$. L'angle critique verre-air est $\arcsin(1/1{,}5)\simeq 41{,}8^\circ$. **Aucun rayon ne traverse donc la lame d'air pour éclairer le doigt** dans cette description. Il faut distinguer ce dioptre verre-air des endroits où la peau est directement au contact du verre.

### I.B — Passage d’une onde électromagnétique sur un dioptre

### I.B.1) Relation de dispersion

### Q12
#### Solution

Dans le vide sans charges ni courants :

$$
\begin{aligned}
\nabla\cdot\vec E&=0,\\
\nabla\cdot\vec B&=0,\\
\nabla\times\vec E&=-\partial_t\vec B,\\
\nabla\times\vec B&=\mu_0\varepsilon_0\,\partial_t\vec E.
\end{aligned}
$$

On prend le rotationnel de l'équation de Maxwell-Faraday et on utilise $\nabla\times(\nabla\times\vec E)=\nabla(\nabla\cdot\vec E)-\Delta\vec E$. Le même calcul s'applique au champ magnétique. Pour $\vec F=\vec E$ ou $\vec B$ :

$$\boxed{\Delta\vec F-\frac{1}{c^2}\partial_t^2\vec F=\vec 0}$$

Ici $c=1/\sqrt{\mu_0\varepsilon_0}$. Pour une onde plane harmonique de pulsation $\omega$, la relation de dispersion est $k^2=\omega^2/c^2$. La vitesse de phase $\omega/k=c$ ne dépend pas de la fréquence : **le vide n'est pas dispersif**.

### Q13
#### Solution

Le remplacement de $\varepsilon_0$ par $n^2\varepsilon_0$ donne

$$
\begin{aligned}
\boxed{k^2=n^2(\omega)\frac{\omega^2}{c^2}},\\
\boxed{v_\varphi=\frac{c}{n(\omega)}}.
\end{aligned}
$$

Puisque l'indice dépend en général de la longueur d'onde dans le vide, donc de la fréquence, **le milieu est en général dispersif**, même en l'absence d'absorption.

### I.B.2) Coefficients de réflexion et de transmission

### Q14
#### Solution

En $z=0$, la continuité de $E_y$ impose $E_{iy}+E_{ry}=E_{ty}$. Les phases spatiales ne dépendent alors que de $x$. Après division par le facteur commun $E_0\exp(-j\omega t_{\rm obs})$, on trouve, pour tout $x$,

$$\boxed{\exp(jk_{ix}x)+r\exp(jk_{rx}x)=t\exp(jk_{tx}x)}\tag{I.1}$$

### Q15
#### Solution

En particulier, en $x=0$, les trois exponentielles valent 1, d'où

$$\boxed{1+r=t}\tag{I.2}$$

### Q16
#### Solution

L'égalité des composantes tangentielles, appliquée aux ondes incidente et réfléchie de même nombre d'onde $nk_0$, impose l'égalité de leurs sinus d'angle, donc **$i'_1=i_1$**. Pour l'onde réfractée propagative dans l'air, le nombre d'onde est $k_0$. De $nk_0\sin i_1=k_0\sin i_2$, il vient **$\sin i_2=n\sin i_1$**.

### Q17
#### Solution

Maxwell-Faraday donne $\vec B=\vec k\times\vec E/\omega$ pour chaque onde. Avec la polarisation selon $y$, on a $B_x=-k_zE_y/\omega$. La composante selon $z$ du vecteur d'onde réfléchi est $-k_{iz}$. La continuité de $B_x$ à l'origine donne donc

$$\boxed{k_{iz}(1-r)=k_{tz}t}\tag{I.3}$$

Ainsi $1-r=\nu t$ avec $\nu=k_{tz}/k_{iz}$, ce qui, avec (I.2), donne les coefficients annoncés.

### Q18
#### Solution

Le vecteur incident a pour norme $nk_0$ et fait l'angle $i_1$ avec $+\vec e_z$ :

$$\boxed{\vec k_i=nk_0\big(\sin i_1\,\vec e_x+\cos i_1\,\vec e_z\big)}$$

### Q19
#### Solution

Posons $s=n\sin i_1$. La conservation de $k_{tx}=k_0s$ et la dispersion dans l'air donnent

$$\boxed{k_{tz}^2=k_0^2(1-s^2)}$$

Notons $\tau$ le temps d'observation.

- Pour $s\leq 1$, on prend $k_{tz}=k_0\sqrt{1-s^2}$, branche sortante. Le champ transmis est
  $$\vec E_t=tE_0\vec e_y\exp\!\left[j\big(k_0sx+k_0\sqrt{1-s^2}\,z-\omega\tau\big)\right].$$
  Pour $s=1$, il est rasant.
- Pour $s>1$, posons $\kappa_o=k_0\sqrt{s^2-1}$. On prend $k_{tz}=+j\kappa_o$ pour que le champ reste borné dans l'air :
  $$\vec E_t=tE_0\vec e_y\exp(-\kappa_o z)\exp[j(k_0sx-\omega\tau)].$$

### Q20
#### Solution

En réflexion totale, l'onde est **évanescente selon $z$ et progressive selon $x$**. La profondeur de pénétration de l'amplitude est

$$\boxed{\delta=\frac{1}{\kappa_o}=\frac{\lambda_0}{2\pi\sqrt{n^2\sin^2 i_1-1}}}$$

Comme $B_x=-j\kappa_o E_y/\omega$, cette composante magnétique est en quadrature avec $E_y$. Leur produit réel instantané a une moyenne nulle : **le flux moyen de Poynting normal au dioptre est nul**, sans que le champ soit nul.

### I.C — Barrière de potentiel et effet tunnel en physique quantique. Analogie avec la réflexion totale frustrée

### I.C.1) Marche de potentiel

### Q21
#### Solution

Pour $x<0$, l'équation de Schrödinger s'écrit $\Phi''+(2mE/\hbar^2)\Phi=0$. Pour $E>0$ :

$$
\begin{aligned}
k&=\frac{\sqrt{2mE}}{\hbar},\\
\boxed{\Phi_G(x)=A\exp(jkx)+B\exp(-jkx)}.&
\end{aligned}
$$

Avec la convention temporelle du sujet, le premier terme est incident et le second réfléchi.

### Q22
#### Solution

Pour $x>0$, on trouve $\Phi_D''+q^2\Phi_D=0$, avec $q^2=2m(E-V_0)/\hbar^2$. La solution générale est $C\exp(jqx)+D\exp(-jqx)$.

- Si $E>V_0$, **$q=\sqrt{2m(E-V_0)}/\hbar$**. Aucune onde n'arrivant de $+\infty$, $D=0$.
- Si $E<V_0$, **$q=j\sqrt{2m(V_0-E)}/\hbar$**. Le second terme divergerait en $+\infty$ : ici encore $D=0$.

### Q23
#### Solution

Le raccordement de la fonction et de sa dérivée donne $A+B=C$ et $k(A-B)=qC$. Avec $r=B/A$, $t=C/A$ et $\nu=q/k$, les équations sont $1+r=t$ et $1-r=\nu t$. Leur résolution donne

$$
\begin{aligned}
\boxed{r=\frac{1-\nu}{1+\nu}},\\
\boxed{t=\frac{2}{1+\nu}}.
\end{aligned}
$$

### Q24
#### Solution

Le courant de probabilité vaut $\vec J=(\hbar/m)\operatorname{Im}(\Psi^*\nabla\Psi)$. Pour une onde plane de vecteur d'onde réel, **$\vec J=(\hbar/m)|\Psi|^2\vec k$**. Le flux réfléchi est dirigé vers $-x$. En rapportant les flux sortants au flux incident :

$$
\begin{aligned}
R&=-\frac{J_{rx}}{J_{ix}}=|r|^2,\\
T&=\frac{J_{tx}}{J_{ix}}=\nu|t|^2.
\end{aligned}
$$

Ici $\nu>0$. Par Q23 :

$$
\begin{aligned}
\boxed{R=\frac{(1-\nu)^2}{(1+\nu)^2}},\\
\boxed{T=\frac{4\nu}{(1+\nu)^2}}.
\end{aligned}
$$

Comme $(1-\nu)^2+4\nu=(1+\nu)^2$, **$R+T=1$** : le flux de probabilité est conservé.

### Q25
#### Solution

Pour $E<V_0$, la fonction transmise décroît exponentiellement et n'a pas de phase spatiale variable. Ainsi $\Phi_D^*\Phi_D'$ est réel, donc $J_{tx}=0$. **$T=0$**, même s'il existe une densité de probabilité non nulle au voisinage de la marche.

### I.C.2) Synthèse I.B.2 et I.C.1

### Q26
#### Solution

Les cinq masques sont, avec la convention spatiale $\exp(+jk_z z)$ en optique :

1. $k_{tz}^2<0$ et **$k_{tz}\in j\mathbb R_+^*$** pour la branche décroissante ;
2. **$\nu=j\sqrt{V_0/E-1}$** ;
3. **$r=(1-\nu)/(1+\nu)$**, de module 1 ;
4. **$\nu=j\sqrt{n^2\sin^2 i_1-1}/(n\cos i_1)$** ;
5. **un champ électromagnétique transmis** non nul dans l'air, sur une profondeur typique $\delta$.

C'est la composante **normale** du vecteur d'onde optique qui joue le rôle de $q$, non le vecteur d'onde entier.

### I.C.3) Effet tunnel et réflexion totale frustrée

### Q27
#### Solution

L'analogie donne, à un facteur préexponentiel près pour une lame d'air épaisse devant $\delta$, $T_{\rm creux}\sim\exp(-2e/\delta)$. Pour $i_1=45^\circ$, $n=1{,}5$ et $\lambda_0=630\,\mathrm{nm}$, la profondeur de Q20 vaut $0{,}284\,\mu\mathrm m$. Ainsi $2e/\delta\simeq 212$ et

$$\boxed{T_{\rm creux}\ \text{est de l'ordre de}\ 10^{-92}}$$

Sous un creux, la réflexion est pratiquement totale. Sous une crête, le contact permet le couplage de la lumière à la peau ; une partie de l'énergie est transmise, diffusée ou absorbée et ne revient pas dans le faisceau réfléchi. **Sur le CCD observant en réflexion, les creux sont clairs et les crêtes sombres.**

## Partie II — Stockage de déchets radioactifs à haute activité

### II.A — Énergie cinétique des particules alpha émises et émission thermique d’un échantillon radioactif

### II.A.1) Quelques données sur la radioactivité alpha

Chaque désintégration étudiée produit un noyau fils de charge $(Z-2)e$ et une particule alpha de charge $2e$.

### II.A.2) Modèle de Gamow (1928)

La particule alpha subit des collisions avec la barrière à la fréquence $f$. La probabilité de franchissement par collision étant $P$, la constante radioactive est $\lambda=Pf$.

### II.A.3) Questions

### Q28
#### Solution

Pour $r>R$, avec le zéro de l'énergie potentielle à l'infini, l'interaction coulombienne est répulsive :

$$\boxed{V(r)=\frac{2(Z-2)e^2}{4\pi\varepsilon_0 r}=\frac{2(Z-2)\alpha\hbar c}{r}}$$

### Q29
#### Solution

Pour $\lambda$ constante, $\mathrm dN/\mathrm dt=-\lambda N$ donne $N(t)=N(0)\exp(-\lambda t)$. La condition $N(T)=N(0)/2$ conduit à

$$\boxed{T=\frac{\ln 2}{\lambda}}$$

### Q30
#### Solution

Dans le puits, $V=-V_0$ et donc **$E_c=E_\alpha+V_0$**. À ces énergies, petites devant $mc^2$, la vitesse est $v=\sqrt{2(E_\alpha+V_0)/m}$. Dans le modèle d'un parcours diamétral, la distance entre deux chocs successifs est $2R$, d'où

$$\boxed{f=\frac{v}{2R}=\frac{c}{2R}\sqrt{\frac{2(E_\alpha+V_0)}{mc^2}}}$$

### Q31
#### Solution

Puisque $P=\exp(-\gamma)$, on a $T=(\ln 2/f)\exp(\gamma)$. Posons $K=2(Z-2)\alpha\sqrt{2mc^2}$ et choisissons une unité de temps $t_u$. Avec l'approximation BKW fournie :

$$
\log_{10}\frac{T}{t_u}\simeq
\frac{\pi K}{\ln 10\,\sqrt{E_\alpha}}
-\frac{4K}{\ln 10\,\sqrt{V_m}}
+\log_{10}\frac{\ln 2}{f t_u}.
$$

Pour les isotopes d'un même élément, $Z$ est fixé, $R$ varie peu et donc $V_m=V(R)$ aussi. La variation de $\log_{10} f$, où $f$ dépend de l'énergie par $\sqrt{E_\alpha+V_0}$, est faible devant celle du terme tunnel. En assimilant les deux derniers termes à une constante $C_2$, on obtient

$$\boxed{\log_{10}(T/t_u)\simeq \frac{C_1}{\sqrt{E_\alpha}}+C_2}$$

Le coefficient $C_1=\pi K/\ln 10$ est positif.

### Q32
#### Solution

L'émission thermique massique est la **puissance déposée sous forme thermique par unité de masse**. En supposant l'énergie cinétique des alpha déposée dans l'échantillon et le recul du noyau fils négligeable, $w\simeq A_m\langle E_\alpha\rangle$. L'activité est $3\times10^{13}\,\mathrm{s^{-1}\,kg^{-1}}$. Pour une énergie représentative de $5\,\mathrm{MeV}$, soit $8\times10^{-13}\,\mathrm J$, on trouve

$$\boxed{w\simeq 24\,\mathrm{W\,kg^{-1}},\quad\text{soit quelques dizaines de watts par kilogramme}}$$

### Q33
#### Solution

**$\rho w$ est la puissance thermique produite par unité de volume**, en $\mathrm{W\,m^{-3}}$ : un volume $\mathrm dV$ de masse $\rho\,\mathrm dV$ produit la puissance $\rho w\,\mathrm dV$.

### II.B — Température d’un fût de stockage

### II.B.1) Présentation d’un fût de stockage

Les deux limites à examiner sont $510\,^\circ\mathrm C$ dans le verre et, pour le stockage sans ventilation, $90\,^\circ\mathrm C$ en paroi.

### II.B.2) Bilan thermique

### Q34
#### Solution

Pour un colis produisant $\mathcal P\simeq 2\,\mathrm{kW}$ dans un volume de verre $V=175\,\mathrm L=0{,}175\,\mathrm{m^3}$, l'émission volumique supposée uniforme est

$$\boxed{u=\frac{\mathcal P}{V}\simeq 1{,}14\times 10^4\,\mathrm{W\,m^{-3}}}$$

### Q35
#### Solution

Orientons $\phi$ vers les $r$ croissants. La couronne de hauteur $H$ et d'épaisseur $\mathrm dr$ reçoit $\phi(r)$ par sa face interne, perd $\phi(r+\mathrm dr)$ par sa face externe et produit $u\,2\pi rH\,\mathrm dr$ au premier ordre. Il n'y a ni flux par les bases ni accumulation en régime quasi-permanent. Le bilan donne

$$\boxed{\frac{\mathrm d\phi}{\mathrm dr}=2\pi rH u}\tag{II.1}$$

### Q36
#### Solution

La loi de Fourier est $\vec j_{\rm th}=-\lambda\nabla T$, où $\lambda$ est ici la conductivité du verre. La densité de flux est radiale et uniforme sur la surface latérale de rayon $r$. D'où

$$\boxed{\phi(r)=-2\pi rH\lambda\frac{\mathrm dT}{\mathrm dr}}\tag{II.2}$$

### Q37
#### Solution

La régularité sur l'axe impose $\phi(0)=0$. L'intégration de (II.1) donne $\phi(r)=\pi Hu r^2$. Par (II.2), $T'(r)=-ur/(2\lambda)$. Avec $R=a$, rayon de la paroi du fût :

$$\boxed{T(r)=T(R)+\frac{u}{4\lambda}(R^2-r^2)}$$

La température maximale est celle de l'axe.

### Q38
#### Solution

À la paroi, le flux surfacique sortant vaut $uR/2$. La loi de Newton donne, avec $T_f$ la température du fluide extérieur :

$$
\begin{aligned}
T(R)-T_f&=\frac{uR}{2h},\\
T(0)-T_f&=\frac{uR}{2h}+\frac{uR^2}{4\lambda}.
\end{aligned}
$$

Avec $R=0{,}215\,\mathrm m$ et $\lambda=1\,\mathrm{W\,m^{-1}\,K^{-1}}$, on obtient les **élévations de température** suivantes. À 50 ans, on prend la puissance proportionnelle à l'activité.

| Situation | $h$ en $\mathrm{W\,m^{-2}\,K^{-1}}$ | $T(R)-T_f$ | $T(0)-T_f$ |
|---|---:|---:|---:|
| Première décennie, ventilé | 25 | $49\,\mathrm K$ | $181\,\mathrm K$ |
| Première décennie, non ventilé | 9 | $137\,\mathrm K$ | $269\,\mathrm K$ |
| Activité divisée par 3, non ventilé | 9 | $45{,}5\,\mathrm K$ | $89{,}5\,\mathrm K$ |

**À température ambiante ordinaire, l'entreposage ventilé est possible initialement, mais pas le stockage profond sans ventilation** : dans ce dernier cas, il faudrait $T_f<-46{,}5\,^\circ\mathrm C$ pour satisfaire le critère de paroi. En ventilation forcée, la paroi est sous $90\,^\circ\mathrm C$ si $T_f<41\,^\circ\mathrm C$ environ, et le cœur reste alors bien sous $510\,^\circ\mathrm C$.

**Après division de l'activité par trois, le stockage sans ventilation est compatible avec les deux limites si $T_f<44{,}5\,^\circ\mathrm C$ environ.** La température extérieure n'étant pas donnée, les températures absolues sont conditionnelles.

### II.C — Fonte du verre

### II.C.1) Verre R7T7

L'enjeu est d'incorporer les déchets sans former de bulles de dioxygène dans la fonte.

### II.C.2) Mesure de l’activité du dioxygène dans un bain de verre

Les électrodes sondent deux activités du dioxygène, mais la même activité $a_O=a_{\mathrm O^{2-}}$ des ions oxyde.

### II.C.3) Questions

### Q39
#### Solution

La demi-équation de réduction est

$$\boxed{\mathrm O_2+4e^-\rightleftharpoons 2\,\mathrm O^{2-}}$$

### Q40
#### Solution

Notons $E_O^\circ$ le potentiel standard du couple. À la température absolue $T$, les deux potentiels de réduction sont

$$
\begin{aligned}
E_{\rm ref}&=E_O^\circ+\frac{RT}{4F}\ln\frac{P_{\mathrm O_2\,ref}/P^\circ}{a_O^2},\\
E_{\rm trav}&=E_O^\circ+\frac{RT}{4F}\ln\frac{f_{\mathrm O_2}/P^\circ}{a_O^2}.
\end{aligned}
$$

Le terme en ions oxyde s'élimine par différence :

$$\boxed{\Delta E=E_{\rm trav}-E_{\rm ref}=\frac{RT}{4F}\ln\frac{f_{\mathrm O_2}}{P_{\mathrm O_2\,ref}}}$$

### Q41
#### Solution

Posons $a_4=a(\mathrm{Ce}^{4+})$, $a_3=a(\mathrm{Ce}^{3+})$ et notons $E_C^\circ$ le potentiel standard du couple du cérium. Son potentiel vaut $E_C^\circ+(RT/F)\ln(a_4/a_3)$. Au seuil, en assimilant l'égalité des quantités à celle des activités comme le suppose le modèle usuel de l'exercice, il vaut $E_C^\circ$. L'égalité avec le potentiel de l'oxygène dans le bain donne

$$\boxed{\log_{10}\frac{f_{\mathrm O_2}^{*}}{P^\circ}=
\frac{4F(E_C^\circ-E_O^\circ)}{RT\ln 10}+2\log_{10}a_O}$$

### Q42
#### Solution

À $T$ et $a_O$ fixés, soustrayons l'égalité des potentiels au seuil de celle au point étudié. Il vient $(RT/F)\ln(a_4/a_3)=(RT/4F)\ln(f_{\mathrm O_2}/f_{\mathrm O_2}^{*})$, donc

$$\boxed{\log_{10}\frac{a_3}{a_4}=\frac14\log_{10}\frac{f_{\mathrm O_2}^{*}}{f_{\mathrm O_2}}}$$

Si $f_{\mathrm O_2}>f_{\mathrm O_2}^{*}$, le rapport est inférieur à 1 : **la forme oxydée Ce(IV) prédomine**.

### Q43
#### Solution

Pour favoriser Ce(III), toutes choses égales par ailleurs :

- **a. Diminuer la pression partielle de dioxygène** au-dessus du bain pour abaisser $f_{\mathrm O_2}$.
- **b. Augmenter la basicité**, donc $a_O$. D'après Q41, $f_{\mathrm O_2}^{*}$ croît comme $a_O^2$, ce qui augmente $a_3/a_4$ à fugacité donnée.
- **c. Ajouter un réducteur**, donneur d'électrons, et non un oxydant.

### Q44
#### Solution

Le fer(II) s'oxyde selon $\mathrm{Fe}^{2+}\to\mathrm{Fe}^{3+}+e^-$. La consommation d'oxygène correspondante s'écrit

$$4\,\mathrm{Fe}^{2+}+\mathrm O_2\longrightarrow 4\,\mathrm{Fe}^{3+}+2\,\mathrm O^{2-}.$$

Avec la réaction du cérium donnée dans le sujet, le bilan net est $\mathrm{Ce}^{4+}+\mathrm{Fe}^{2+}\to\mathrm{Ce}^{3+}+\mathrm{Fe}^{3+}$. **Sans fritte réductrice, la fugacité peut dépasser la pression de l'ordre de $1\,\mathrm{atm}$ indiquée sur la figure 16 : le bain peut former des bulles. Avec la fritte à redox contrôlé, la fugacité reste plus basse, en deçà du seuil de bullage dans les conditions représentées.** Le cérium peut ainsi être réduit sans accumulation dommageable de dioxygène.

## Bilan

Le contraste optique ne résulte pas du flou des creux : leur profondeur est plus de cent fois la longueur de pénétration du champ, alors que le contact des crêtes perturbe la réflexion totale. Pour le colis, la production volumique fixe l'écart cœur-paroi, la convection fixe l'écart paroi-air. Lors de la fusion du verre, c'est la fugacité de l'oxygène, reliée au potentiel redox par Nernst, qu'il faut maîtriser.
