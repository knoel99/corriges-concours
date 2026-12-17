# Centrale-Supélec MP — Physique-chimie 1 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

**Vie et mort d’un photon** — L’épreuve dure 4 heures, calculatrice autorisée. Elle comporte 47 questions en trois parties indépendantes : préparation et détection de l’atome sonde (Q1–Q27), stockage du photon dans une cavité micro-ondes (Q28–Q40), puis lecture du nombre de photons par un déphasage de l’atome (Q41–Q47).

## Partie I — Étude des atomes de Rydberg circulaires

**I.A – Préliminaires**

### Q1
#### Solution

La configuration fondamentale du rubidium est
$$1s^2\,2s^2\,2p^6\,3s^2\,3p^6\,4s^2\,3d^{10}\,4p^6\,\boxed{5s^1}.$$
Le cœur est celui du krypton. **L’unique électron de valence est l’électron $5s$ ; le rubidium est un métal alcalin** (groupe 1).

### Q2
#### Solution

L’électron est de charge négative et le cœur qui l’attire a une charge effective positive. Avec le zéro d’énergie à l’infini, cette interaction correspond à **une énergie potentielle négative** : il faut fournir du travail pour séparer l’électron du cœur.

### Q3
#### Solution

Près du noyau, le terme coulombien singulier est celui de la charge nucléaire $+Ze$ : **$Z(0)=Z$** au sens de la limite. Loin de l’atome, le noyau et les $Z-1$ autres électrons forment un cœur de charge totale $+e$ : **$Z(+\infty)=1$**. C’est l’effet d’écran des électrons internes.

### Q4
#### Solution

Puisque $q/r$ est une énergie, $[q]=ML^3T^{-2}$ ; par ailleurs $[\hbar]=ML^2T^{-1}$. L’identification de $\hbar^\alpha q^\beta m_e^\gamma$ à une longueur impose, respectivement en masse, temps et longueur,
$$
\begin{aligned}
\alpha+\beta+\gamma&=0,\\
-\alpha-2\beta&=0,\\
2\alpha+3\beta&=1.
\end{aligned}
$$
La deuxième équation donne $\alpha=-2\beta$, la troisième donne alors $\beta=-1$, puis la première donne $\gamma=-1$. Ainsi $(\alpha,\beta,\gamma)=(2,-1,-1)$ et
$$\boxed{a_0=\frac{\hbar^2}{m_e q}\simeq 5{,}3\times10^{-11}\ \mathrm m}.$$

**I.B – Atomes de Rydberg**

**I.B.1) Étude classique**

### Q5
#### Solution

À grand $n$, l’électron excité séjourne essentiellement loin des couches internes. Le cœur, resté inchangé, agit alors comme une charge ponctuelle $+e$. Dans cette approximation,
$$\boxed{U(r)=-\frac{q}{r}}.$$

### Q6
#### Solution

La force $-q\vec e_r/r^2$ est centrale. Son moment en $O$ est nul, donc le théorème du moment cinétique donne $\mathrm d\vec{\mathcal L}/\mathrm dt=\vec 0$. Comme $\vec{\mathcal L}=\vec r\times m_e\vec v$, le vecteur $\vec r$ reste orthogonal au vecteur fixe $\vec{\mathcal L}$. Pour $\vec{\mathcal L}=\mathcal L\vec e_z$ non nul, **le mouvement a lieu dans le plan $Oxy$**. La composante azimutale de la vitesse valant $r\dot\varphi$ dans ce plan,
$$\boxed{\mathcal L=m_e r^2\dot\varphi}.$$

### Q7
#### Solution

La seule force dérive d’un potentiel indépendant du temps : **l’énergie mécanique est constante**. Avec $v^2=\dot r^2+r^2\dot\varphi^2$, l’élimination de $\dot\varphi$ donne
$$\mathcal E_m=\frac12m_e\dot r^2+\mathcal E_{p,\mathrm{eff}}(r),$$
où
$$\boxed{\mathcal E_{p,\mathrm{eff}}(r)=\frac{\mathcal L^2}{2m_e r^2}-\frac qr}.$$

### Q8
#### Solution

L’équation radiale est $m_e\ddot r=-\mathcal E_{p,\mathrm{eff}}'(r)$. Une orbite circulaire exige un rayon constant, donc un point stationnaire du potentiel effectif. Or
$$\mathcal E_{p,\mathrm{eff}}'(r)=\frac{qr-\mathcal L^2/m_e}{r^3}.$$
Cette dérivée passe du signe négatif au signe positif à son unique zéro : il s’agit d’un minimum. Ainsi
$$\boxed{r_C=\frac{\mathcal L^2}{m_e q}=\frac{\mathcal L^2}{\hbar^2}a_0}.$$

**I.B.2) Étude quantique**

### Q9
#### Solution

En substituant $\Psi=\Phi\chi$ dans l’équation de Schrödinger et en divisant par $\Phi\chi$, on obtient
$$i\hbar\frac{\chi'}{\chi}=-\frac{\hbar^2}{2m_e}\frac{\Delta\Phi}{\Phi}-\frac qr.$$
Les deux membres dépendent de variables indépendantes : ils sont égaux à une constante $\mathcal E$, l’énergie de l’état stationnaire. Par intégration,
$$\boxed{\chi(t)=A\exp(-i\mathcal E t/\hbar)}.$$

### Q10
#### Solution

L’électron est lié et le seuil du continuum correspond à un électron immobile à l’infini, d’énergie nulle. Donc **$\mathcal E<0$**.

### Q11
#### Solution

Pour un nombre quantique principal $n$ fixé,
$$\boxed{\ell\in\{0,1,\ldots,n-1\}}.$$

### Q12
#### Solution

Dans (I.1), le terme centrifuge vaut $\hbar^2\ell(\ell+1)/(2m_e r^2)$. Son identification au terme de Q7 donne
$$\boxed{\mathcal L^2=\hbar^2\ell(\ell+1)}.$$
Le maximum à $n$ fixé correspond à $\ell=n-1$ :
$$\boxed{\mathcal L_{\max}^2=\hbar^2 n(n-1)}.$$

### Q13
#### Solution

En portant la valeur maximale de Q12 dans le rayon classique de Q8, on trouve
$$\boxed{r_C=n(n-1)a_0\simeq n^2a_0\quad(n\gg1)}.$$

### Q14
#### Solution

Avec $r=a_0\rho$, on multiplie (I.1) par $-2m_ea_0^2/\hbar^2$. Comme $m_eqa_0=\hbar^2$, il vient
$$\frac{\mathrm d^2u}{\mathrm d\rho^2}+
\left[-\frac{\ell(\ell+1)}{\rho^2}+\frac2\rho+\frac{2m_ea_0^2\mathcal E}{\hbar^2}\right]u=0.$$
On retrouve (I.2) en posant $\epsilon=-\mathcal E/\mathcal E_0$, avec
$$\boxed{\mathcal E_0=\frac{\hbar^2}{2m_ea_0^2}=\frac{q}{2a_0}}.$$
C’est l’énergie de Rydberg, environ **$13{,}6\ \mathrm{eV}$** ($13{,}7\ \mathrm{eV}$ avec les constantes arrondies du formulaire).

**I.C – Atomes de Rydberg circulaires**

### Q15
#### Solution

On intègre $|\Phi|^2r^2\sin\theta\,\mathrm d\theta\,\mathrm d\varphi\,\mathrm dr$ sur toutes les directions. Le module de la fonction d’onde est indépendant de $\varphi$, d’où
$$\boxed{\mathrm dP=2\pi A(n)^2 r^2\left(\frac r{a_0}\right)^{2n-2}e^{-2r/(na_0)}
\left(\int_0^\pi\sin^{2n-1}\theta\,\mathrm d\theta\right)\mathrm dr}.$$

### Q16
#### Solution

La densité radiale est proportionnelle à $r^{2n}e^{-2r/(na_0)}$. Pour $r>0$, sa dérivée logarithmique vaut
$$\frac{2n}{r}-\frac{2}{na_0}.$$
Elle change de signe de $+$ à $-$ en
$$\boxed{r_{\max}=n^2a_0}.$$
Le maximum de probabilité et le rayon classique $n(n-1)a_0$ coïncident **à une correction relative d’ordre $1/n$**.

### Q17
#### Solution

Pour $n=50$,
$$\boxed{r_{\max}=50^2a_0\simeq 1{,}3\times10^{-7}\ \mathrm m\simeq 130\ \mathrm{nm}}.$$
Ce rayon est $2\,500$ fois le rayon de Bohr et de l’ordre de mille fois la taille caractéristique d’un atome ordinaire : d’où la qualification d’**atome géant**.

### Q18
#### Solution

Pour $n\gg1$, les dispersions $\Delta r/r$ et $\Delta\theta$ sont petites. La probabilité se concentre au voisinage de $r=r_{\max}\simeq r_C$ et de $\theta=\pi/2$, uniformément en $\varphi$. **La région de présence reproduit donc le cercle classique**, sans que l’état stationnaire décrive une particule localisée en un point et suivant une trajectoire déterminée.

### Q19
#### Solution

Puisque $\Phi=(u/r)Y$, il faut multiplier la partie radiale de (I.3) par $r$ :
$$\boxed{u(\rho)\propto \rho^n e^{-\rho/n}}.$$
On en déduit
$$\frac{u''}{u}=\frac{n(n-1)}{\rho^2}-\frac2\rho+\frac1{n^2}.$$
Pour $\ell=n-1$, les termes en $1/\rho^2$ et $1/\rho$ s’annulent dans (I.2). Il reste
$$\boxed{\epsilon=\frac1{n^2}},\qquad \boxed{\mathcal E_n=-\frac{\mathcal E_0}{n^2}}.$$
On retrouve le spectre hydrogénoïde : à grand $n$, les niveaux se resserrent au voisinage du seuil d’ionisation.

### Q20
#### Solution

Le photon de transition a pour énergie $\mathcal E_{51}-\mathcal E_{50}=h\nu_{\mathrm{at}}$. Ainsi
$$\boxed{\nu_{\mathrm{at}}=\frac{\mathcal E_0}{h}\left(\frac1{50^2}-\frac1{51^2}\right)\simeq5{,}1\times10^{10}\ \mathrm{Hz}}.$$
C’est une **micro-onde** de fréquence voisine de $51\ \mathrm{GHz}$, de longueur d’onde voisine de $5{,}9\ \mathrm{mm}$.

**I.D – Détection des atomes de Rydberg circulaires**

### Q21
#### Solution

À $r\simeq10^{-10}\ \mathrm m$ du proton,
$$\boxed{E_p=\frac{e}{4\pi\varepsilon_0r^2}\sim10^{11}\ \mathrm{V\,m^{-1}}}.$$
Un champ extérieur de cet ordre exerce sur l’électron une force comparable à l’attraction du proton, ou fournit sur la taille de l’atome un travail comparable à l’énergie de liaison. C’est une **estimation d’échelle**, non un seuil d’ionisation exact.

### Q22
#### Solution

Plus $n$ est grand, plus l’électron est éloigné du cœur et faiblement lié. Il faut donc classer les champs critiques par ordre décroissant quand $n$ augmente.

| État $n$ | $E_{c,n}$ en $\mathrm{V\,m^{-1}}$ |
|---|---:|
| 50 | $1{,}60\times10^4$ |
| 51 | $1{,}48\times10^4$ |
| 52 | $1{,}36\times10^4$ |

### Q23
#### Solution

La force sur un électron est $\vec F=e\,\mathrm{grad}\,V$. Pour extraire l’électron vers $b$, puis l’accélérer d’électrode en électrode vers le multiplicateur, les potentiels doivent croître dans le sens de parcours. Dans ce fonctionnement,
$$\boxed{V_a<V_b<V_c<V_d<V_e<V_f}.$$
L’inégalité entre $a$ et $b$ vaut pendant l’extraction ; au départ de la rampe de Q25, $V_a=V_b$.

### Q24
#### Solution

La durée $\Delta t$ pendant laquelle la rampe raide donne un signal est le temps mis par l’atome pour traverser le diamètre utile $D=6\ \mathrm{mm}$. L’annexe indique une largeur de l’ordre de $20\ \mu\mathrm s$, d’où
$$\boxed{v\simeq\frac D{\Delta t}\simeq3\times10^2\ \mathrm{m\,s^{-1}}}.$$
C’est cohérent avec un parcours d’environ $170\ \mathrm{mm}$ jusqu’au centre du diaphragme en $t_c\simeq515\ \mu\mathrm s$, soit environ $330\ \mathrm{m\,s^{-1}}$.

### Q25
#### Solution

Notons $g=4\ \mathrm{mm}$ l’entrefer $ab$. Le champ croissant a pour norme $E(t)=(V_b-V_a(t))/g=-K(t-t_0)/g$. Le premier pic, en $b_1=515{,}4\ \mu\mathrm s$, correspond au champ le plus faible, donc à $n=51$ ; le second, en $b_2=519{,}2\ \mu\mathrm s$, à $n=50$. En soustrayant les deux conditions d’ionisation,
$$\boxed{K=-g\frac{E_{c,50}-E_{c,51}}{b_2-b_1}\simeq-1{,}26\ \mathrm{V}/\mu\mathrm s}.$$
L’extrapolation au champ nul donne
$$\boxed{t_0=b_1-E_{c,51}\frac{b_2-b_1}{E_{c,50}-E_{c,51}}\simeq468{,}5\ \mu\mathrm s}.$$
La tension part de $32\ \mathrm V$ et **décroît**.

### Q26
#### Solution

**Rampe trop rapide :** les instants de franchissement des deux champs critiques se rapprochent et risquent de ne plus être résolus par le détecteur. **Rampe trop lente :** les deux champs ne sont plus balayés pendant le temps de passage devant le diaphragme ; des électrons ne sont pas collectés.

### Q27
#### Solution

Pour minimiser le nombre d’erreurs avec une seule frontière entre les pics, on choisit l’intersection des deux signaux ajustés située entre $b_1$ et $b_2$. Elle vérifie
$$\frac{(t_l-b_2)^2}{c_2^2}-\frac{(t_l-b_1)^2}{c_1^2}=\ln\frac{a_2}{a_1}.$$
On trouve **$t_l\simeq517{,}4\ \mu\mathrm s$** (le simple milieu donne $517{,}3\ \mu\mathrm s$). Avant cette limite on attribue l’événement à **$n=51$**, après à **$n=50$**. Le recouvrement des distributions d’ionisation entraîne des erreurs résiduelles ; les fluctuations de la rampe ou de son déclenchement, les inhomogénéités de champ et la résolution temporelle du détecteur peuvent les accroître.

## Partie II — Étude de la cavité micro-ondes

**II.A – Miroirs plans**

### Q28
#### Solution

Au miroir droit, $s_1(d,t)=r_Ms_0(d,t)$. L’onde réfléchie se propage selon $-z$ ; au point $z$, elle a effectué le trajet supplémentaire $2(d-z)$. Avec $k=2\pi/\lambda_0$,
$$\boxed{s_1(z,t)=r_M e^{-2ik(d-z)}s_0(z,t)}.$$

### Q29
#### Solution

Un aller-retour multiplie l’amplitude par $r_M^2$ et apporte un retard de phase $2kd=\Phi$. Avec $R=r_M^2$, on a donc
$$\boxed{s_2=R e^{-i\Phi}s_0},\qquad \boxed{s_3=R e^{-i\Phi}s_1}.$$

### Q30
#### Solution

Dans chaque sens de propagation les amplitudes forment une suite géométrique de raison $R e^{-i\Phi}$, de module inférieur à un. Les sommes cohérentes sont
$$\boxed{s_+(z,t)=\frac{s_0(z,t)}{1-R e^{-i\Phi}}},\qquad
\boxed{s_-(z,t)=\frac{s_1(z,t)}{1-R e^{-i\Phi}}}.$$

### Q31
#### Solution

Le dénominateur de (II.1) est minimal pour $\Phi=2\pi m$. Comme $\Phi=4\pi d\nu/c$, les fréquences positives de résonance sont
$$\boxed{\nu_{\mathrm{cav},m}=\frac{mc}{2d},\qquad m=1,2,\ldots}.$$

### Q32
#### Solution

À mi-hauteur du pic centré en zéro, $M\sin^2(\delta\Phi/4)=1$. Puisque $M\gg1$,
$$\delta\Phi=4\arcsin(1/\sqrt M)\simeq\frac4{\sqrt M}.$$
La relation entre phase et fréquence donne alors
$$\boxed{\delta\nu=\frac{c\,\delta\Phi}{4\pi d}\simeq\frac{c(1-R)}{2\pi d\sqrt R}}.$$
On peut remplacer $\sqrt R$ par $1$ à l’ordre dominant.

### Q33
#### Solution

La durée spectrale typique est de l’ordre de l’inverse de la largeur :
$$\frac1{\delta\nu}\simeq\frac{2\pi d}{c(1-R)}.$$
Si l’on définit plus précisément la durée de vie $\tau$ par une décroissance de l’énergie en $e^{-t/\tau}$, l’amplitude décroît en $e^{-t/(2\tau)}$. La raie lorentzienne correspondante a pour largeur totale en pulsation $1/\tau$. Avec cette convention,
$$\boxed{\tau=\frac1{2\pi\delta\nu}\simeq\frac{d}{c(1-R)}}.$$

### Q34
#### Solution

Prenons le départ juste après une réflexion. La probabilité de sortie à la $j$-ième rencontre est $(1-R)R^{j-1}$. Le nombre moyen de traversées est celui d’une loi géométrique, soit $1/(1-R)$. Chaque traversée dure $d/c$, d’où
$$\boxed{\langle t\rangle=\frac{d}{c(1-R)}}.$$
Un départ en un point quelconque change au plus le temps du premier trajet, négligeable ici devant $\langle t\rangle$.

### Q35
#### Solution

Pour $\langle t\rangle=100\ \mathrm{ms}$,
$$\boxed{1-R=\frac{d}{c\langle t\rangle}\simeq8{,}9\times10^{-10}}.$$
La perte admissible est inférieure à un milliardième par rencontre ; le photon effectue en moyenne de l’ordre d’un milliard de traversées.

### Q36
#### Solution

Le champ micro-onde induit des courants à la surface des miroirs. **Le revêtement supraconducteur réduit fortement les pertes par effet Joule**, donc l’absorption du photon et l’amortissement du mode. Cela ne supprime pas les pertes géométriques.

**II.B – Miroirs sphériques**

### Q37
#### Solution

Pour estimer la perte des disques *plans*, prenons un faisceau remplissant le miroir, diffracté sous un demi-angle typique $\theta\sim\lambda_0/(2a)$. À $51{,}1\ \mathrm{GHz}$, $\lambda_0=c/\nu\simeq5{,}87\ \mathrm{mm}$ et $\theta\sim0{,}12\ \mathrm{rad}$. Le rayon éclairé en face est estimé à $a+d\theta$. Dans un modèle d’éclairement uniforme sur ce disque, la fraction d’énergie recaptée à chaque traversée vaut
$$f\simeq\left(\frac{a}{a+d\theta}\right)^2\simeq0{,}79.$$
Après $N$ traversées la fraction restante est $f^N$. En posant $f^N=10^{-3}$, on trouve environ trente traversées, soit
$$\boxed{\tau_{\mathrm{diff}}\simeq\frac dc\,\frac{\ln(1000)}{-\ln f}\sim 3\times10^{-9}\ \mathrm s}.$$
Le coefficient numérique dépend du modèle de diffraction. **Quelques nanosecondes pour perdre presque toute l’énergie sont incompatibles avec un stockage de $100\ \mathrm{ms}$.**

### Q38
#### Solution

Posons $z_m=d'/2$ et $z_R=\sqrt{z_m(R_M-z_m)}$. Les dimensions fournies donnent $z_R\simeq19{,}0\ \mathrm{mm}$. La formule du col devient
$$\boxed{w_0=\sqrt{\frac{\lambda_0 z_R}{\pi}}\simeq5{,}96\ \mathrm{mm}}.$$

### Q39
#### Solution

Sur l’axe, la phase varie de $\pi$ entre deux nœuds consécutifs. Il y a $p$ fuseaux entre les miroirs, donc une variation totale de $p\pi$. Par symétrie,
$$\boxed{|\Phi(0,d'/2)-\Phi(0,0)|=\frac{p\pi}{2}}.$$
Le ventre central impose $p$ impair. Avec la phase de (II.2), la variation entre le centre et le miroir droit vaut
$$\frac{\pi d'}{\lambda_0}-\arctan\!\left(\frac{d'}{2z_R}\right)\simeq14{,}1\ \mathrm{rad}.$$
On en déduit **$p=9$ ventres**.

### Q40
#### Solution

Un fuseau est compris entre deux nœuds successifs. Sa longueur axiale est de l’ordre de $\lambda_0/2$ et sa longueur moyenne vaut
$$\boxed{\frac{d'}p\simeq3{,}1\ \mathrm{mm}}.$$
Le jet de diamètre $0{,}7\ \mathrm{mm}$ est centré sur un ventre. Son épaisseur est sensiblement inférieure à celle du fuseau : **les atomes passent près du même maximum axial du champ**.

## Partie III — Couplage entre un atome de Rydberg et la cavité

**III.A – Représentation électrocinétique du couplage atome-photon**

### Q41
#### Solution

Une maille $LC$ isolée vérifie $L\ddot i+i/C=0$. Les pulsations propres sont
$$\boxed{\omega_{\mathrm{at}}=\frac1{\sqrt{LC_{\mathrm{at}}}}},\qquad
\boxed{\omega_{\mathrm{cav}}=\frac1{\sqrt{LC_{\mathrm{cav}}}}}.$$

### Q42
#### Solution

L’absence de résistance signifie **l’absence de pertes d’énergie vers l’extérieur**. On néglige la désexcitation irréversible de l’atome, notamment par émission spontanée dans d’autres modes, et l’amortissement de la cavité par absorption, transmission ou diffraction. L’échange d’énergie entre les deux systèmes n’est pas une perte de l’ensemble.

### Q43
#### Solution

Avec la convention de mutuelle du sujet, la dérivée de la loi des mailles donne
$$
\begin{aligned}
\ddot i_{\mathrm{cav}}+\frac ML\ddot i_{\mathrm{at}}+\omega_{\mathrm{cav}}^2 i_{\mathrm{cav}}&=0,\\
\ddot i_{\mathrm{at}}+\frac ML\ddot i_{\mathrm{cav}}+\omega_{\mathrm{at}}^2 i_{\mathrm{at}}&=0.
\end{aligned}
$$
Les deux pulsations sont $\omega_0-\delta/2$ pour la cavité et $\omega_0+\delta/2$ pour l’atome. Dans leurs carrés on néglige $\delta^2/4$ devant les termes retenus. On obtient (III.1) avec
$$\boxed{\Omega=\frac{M}{L}\omega_0},\qquad \boxed{\varepsilon=\omega_0\delta}.$$

### Q44
#### Solution

La substitution $\mathrm d^2/\mathrm dt^2\mapsto-\omega^2$ conduit à un système linéaire homogène en $I_{c0},I_{a0}$. Pour un mode non nul, son déterminant doit s’annuler :
$$(\omega_0^2-\omega^2)^2-\varepsilon^2-\frac{\Omega^2}{\omega_0^2}\omega^4=0.$$
Le polynôme demandé est donc
$$\boxed{\left(1-\frac{\Omega^2}{\omega_0^2}\right)\omega^4-2\omega_0^2\omega^2+\omega_0^4-\varepsilon^2=0}.$$

**III.B – Couplage atome-photon de la cavité**

### Q45
#### Solution

Notons $\eta=\Omega^2/(4\delta)>0$ dans le régime considéré et désignons les états par $(n,N_{\mathrm{ph}})$. En unités de $\hbar$, les niveaux non couplés sont, de bas en haut, $0$, $\omega_{\mathrm{cav}}$, $\omega_{\mathrm{at}}$, $\omega_{\mathrm{at}}+\omega_{\mathrm{cav}}$. Puisque $\omega_-=\omega_{\mathrm{cav}}-\eta$ et $\omega_+=\omega_{\mathrm{at}}+\eta$, le schéma se complète ainsi (écarts non à l’échelle) :

```text
Énergie ↑     Sans couplage            Avec couplage
                                       ·······  (51,1) monte de 2ħη
              ───────  (51,1)

                                       ·······  (51,0) monte de ħη
              ───────  (51,0)
              ───────  (50,1)
                                       ·······  (50,1) descend de ħη

              ───────  (50,0)          ·······  (50,0) inchangé
```

### Q46
#### Solution

Sans photon, le niveau inférieur est inchangé et le niveau supérieur monte de $\hbar\eta$. Ainsi $\hbar\omega'_{\mathrm{at}}=\hbar(\omega_{\mathrm{at}}+\eta)$ et
$$\boxed{\Delta\omega_{\mathrm{at}}^{(0\,\mathrm{ph})}=\frac{\Omega^2}{4\delta}}.$$

### Q47
#### Solution

À un photon, le niveau $(51,1)$ monte de $2\hbar\eta$ tandis que $(50,1)$ descend de $\hbar\eta$. L’écart augmente donc de $3\hbar\eta$ :
$$\boxed{\Delta\omega_{\mathrm{at}}^{(1\,\mathrm{ph})}=\frac{3\Omega^2}{4\delta}}.$$
La présence du photon, par rapport au vide, ajoute à la phase atomique $\Omega^2t_{\mathrm{cav}}/(2\delta)$.

## Bilan

La transition entre les deux états circulaires sélectionnés se situe vers $51\ \mathrm{GHz}$. Le confinement du champ exige à la fois une très faible absorption et une géométrie limitant la diffraction. En régime désaccordé, le nombre de photons modifie l’écart entre les niveaux atomiques : on lit ce déphasage sur l’état final de l’atome, sans avoir à absorber le photon mesuré.
