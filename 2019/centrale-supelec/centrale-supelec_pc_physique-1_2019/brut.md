# Centrale-Supélec PC — Physique 1 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L'épreuve, d'une durée de 4 h, calculatrice autorisée, suit un gaz de rubidium 87 depuis un four jusqu'au voisinage de la condensation de Bose-Einstein. Les 45 questions portent successivement sur le critère de condensation, la formation du jet, le ralentissement et le piégeage par laser, puis le confinement magnétique, l'évaporation et l'imagerie du gaz. On note $M$ la masse d'un atome et l'on néglige le poids.

## Partie I — Le critère de condensation

### Q1
#### Solution

$k_BT$ est une énergie ; son quotient par $M$ a la dimension d'une vitesse au carré. À une constante multiplicative sans dimension près, on obtient

$$\boxed{V_T=\sqrt{\frac{k_BT}{M}}}$$

### Q2
#### Solution

La longueur d'onde de de Broglie d'un atome d'impulsion $p$ est $h/p$. Avec l'impulsion thermique caractéristique $p_T=MV_T$, la définition du sujet donne

$$\boxed{\Lambda_T=\frac{1}{\sqrt{2\pi}}\frac{h}{p_T}}$$

C'est donc une longueur d'onde de de Broglie évaluée à l'échelle des impulsions d'agitation thermique.

### Q3
#### Solution

La distance interatomique typique est $d=(n^\star)^{-1/3}$. Ainsi,

$$\mathcal D=\left(\frac{\Lambda_T}{d}\right)^3$$

Pour $\mathcal D$ de l'ordre de l'unité, **les fonctions d'onde d'atomes voisins se recouvrent**. On ne peut plus traiter les atomes identiques comme des particules classiques discernables ; leur statistique quantique intervient.

### Q4
#### Solution

En résolvant $n^\star\Lambda_{T_c}^3=\mathcal D_c$ par rapport à $T_c$, on trouve

$$\boxed{T_c=\frac{h^2}{2\pi M k_B}\left(\frac{n^\star}{\mathcal D_c}\right)^{2/3}}$$

Pour $n^\star=1{,}0\times10^{19}\ \mathrm{m^{-3}}$ et $\mathcal D_c=2{,}612$, **$T_c\simeq8{,}6\times10^{-8}\ \mathrm K$**, soit $86\ \mathrm{nK}$.

## Partie II — Du four à la mélasse transverse

### II.A — Le four

### Q5
#### Solution

À $T_F\simeq403\ \mathrm K$, la vitesse quadratique moyenne dans le four vaut, par équipartition,

$$v_{\mathrm{qm}}=\sqrt{\frac{3k_BT_F}{M}}\simeq3{,}4\times10^2\ \mathrm{m\,s^{-1}}$$

L'échappement par le trou favorise les atomes rapides, sans changer cet ordre de grandeur : **quelques centaines de mètres par seconde**.

### Q6
#### Solution

En assimilant la vapeur saturante à un gaz parfait, on obtient

$$n_F^\star=\frac{p_{\mathrm{sat}}}{k_BT_F}\simeq1{,}8\times10^{19}\ \mathrm{m^{-3}}$$

La longueur d'onde thermique est $\Lambda_{T_F}\simeq9{,}3\times10^{-12}\ \mathrm m$. D'où

$$\boxed{\mathcal D_F=n_F^\star\Lambda_{T_F}^3\simeq1{,}5\times10^{-14}}$$

### II.B — La mélasse optique transverse

### Q7
#### Solution

La projection du principe fondamental de la dynamique sur $Ox$ donne

$$\boxed{\frac{\mathrm dv_x}{\mathrm dt}+\frac{v_x}{\tau}=0}$$

La constante de temps est $\tau=M/\alpha\simeq4{,}8\times10^{-5}\ \mathrm s$.

### Q8
#### Solution

La vitesse $v_z$ est constante. Le temps de traversée vaut $t_L=L/v_z$, soit environ $2{,}0\times10^{-4}\ \mathrm s$ pour $v_z=300\ \mathrm{m\,s^{-1}}$. Pour chaque composante transverse $i=x,y$,

$$v_i(t_L)=v_i(0)\exp\left(-\frac{L}{v_z\tau}\right)$$

Le temps de traversée est d'environ $4\tau$ : **il ne reste que quelques pour cent de la vitesse transverse initiale** pour ces atomes. Le jet est collimaté.

### Q9
#### Solution

Pour le jet dirigé suivant $+Oz$, $j=n_J^\star\langle v_z\rangle$. En prenant $\langle v_z\rangle$ de l'ordre de $300\ \mathrm{m\,s^{-1}}$,

$$\boxed{n_J^\star=\frac{j}{\langle v_z\rangle}\sim10^{12}\ \mathrm{m^{-3}}}$$

## Partie III — Le ralentisseur et le piège magnéto-optique

### III.A — Interaction entre les atomes et les photons du laser ralentisseur

**III.A.1) Champ électrique du laser ralentisseur**

### Q10
#### Solution

Pour un faisceau de rayon minimal $w_0$, le demi-angle de diffraction est de l'ordre de $\lambda_0/(2w_0)$, soit $10^{-4}\ \mathrm{rad}$. La diffraction modifie peu la section sur une longueur $L$ si $L\theta\ll w_0$, soit ici $L\ll 2\times10^1\ \mathrm m$ en ordre de grandeur.

À titre de comparaison, pour $v=300\ \mathrm{m\,s^{-1}}$, la longueur de freinage idéal à la force maximale $(h/\lambda_0)\Gamma/2$ est $Mv^2\lambda_0/(h\Gamma)\simeq0{,}42\ \mathrm m$. **À cette échelle, l'approximation d'onde plane sur le jet est justifiée.** La cote exacte du ralentisseur n'est pas lisible dans l'extrait.

### Q11
#### Solution

Le vecteur d'onde est $-k\vec e_z$, avec $k=\omega/c$. À une phase constante près,

$$\boxed{\vec E(z,t)=E_0\cos(\omega t+kz)\,\vec e_x}$$

**III.A.2) Modèle de l'électron élastiquement lié**

### Q12
#### Solution

La condition $\hbar\omega_0=\Delta\mathcal E_0$ donne

$$\boxed{\lambda_{\mathrm{res}}=\frac{hc}{\Delta\mathcal E_0}\simeq7{,}82\times10^{-7}\ \mathrm m}$$

Le facteur de qualité est défini par le coefficient d'amortissement $\omega_0/Q$ de l'équation canonique du second ordre. Avec $\omega_0\simeq2{,}41\times10^{15}\ \mathrm{rad\,s^{-1}}$,

$$\boxed{Q=\frac{\omega_0}{\Gamma}\simeq6{,}5\times10^7}$$

### Q13
#### Solution

L'amplitude complexe du déplacement s'obtient en divisant l'excitation complexe par $\omega_0^2-\omega^2+\mathrm i\Gamma\omega$. Son module est

$$\boxed{X(\omega)=\frac{|q_e|E_0/m_e}{\sqrt{(\omega_0^2-\omega^2)^2+\Gamma^2\omega^2}}}$$

### Q14
#### Solution

Le maximum de $X$ minimise le carré du dénominateur de Q13. Sa dérivée par rapport à $\omega$ est $2\omega[2(\omega^2-\omega_0^2)+\Gamma^2]$. Le minimum à pulsation positive correspond ici à

$$\boxed{\omega_r=\sqrt{\omega_0^2-\frac{\Gamma^2}{2}}}$$

Comme $Q\gg1$, l'écart relatif vaut

$$\left|\frac{\omega_r-\omega_0}{\omega_0}\right|=1-\sqrt{1-\frac{1}{2Q^2}}\simeq\frac{1}{4Q^2}\simeq5{,}9\times10^{-17}$$

**Les deux pulsations sont indiscernables à la précision utile.**

### Q15
#### Solution

**$X_{\max}$ est l'amplitude au sommet du pic de résonance.** Dans l'approximation donnée, le sommet est en $\delta=0$ et $X_{\max}\simeq X(\omega_0)=|q_e|E_0/(m_e\Gamma\omega_0)$.

### Q16
#### Solution

On multiplie l'équation du mouvement par $m_e\dot x$. La dérivée de l'énergie mécanique est la somme des puissances de la force électrique et du frottement. Sa moyenne sur une période est nulle en régime établi, donc

$$P=-\langle P_f\rangle=m_e\Gamma\langle\dot x^2\rangle=\frac{m_e\Gamma\omega^2X^2}{2}$$

Près de la résonance, on remplace $\omega$ par $\omega_0$ dans le préfacteur et on utilise Q15 :

$$\boxed{P(\delta)\simeq\frac{P_{\max}}{1+\delta^2}}$$

$$\boxed{P_{\max}=\frac{q_e^2E_0^2}{2m_e\Gamma}}$$

**III.A.3) Expression de la force hors résonance**

### Q17
#### Solution

$F$ est une lorentzienne paire, d'asymptote $F=0$. Points du tracé :

| $\delta$ | $-2$ | $-1$ | $0$ | $1$ | $2$ |
|---|---:|---:|---:|---:|---:|
| $F/F_{\max}$ | $1/5$ | $1/2$ | $1$ | $1/2$ | $1/5$ |

Si $v_i=300\ \mathrm{m\,s^{-1}}$ réalise la résonance, alors $\delta=2\omega_L(v_z-v_i)/(\Gamma c)$. La force est divisée par cinq pour $|\delta|=2$. Sur la branche de ralentissement,

$$\boxed{v'_z=v_i-\frac{\Gamma c}{\omega_L}\simeq295{,}4\ \mathrm{m\,s^{-1}}}$$

On a utilisé $\omega_L\simeq2\pi c/\lambda_0$. **Une perte de vitesse d'à peine $4{,}6\ \mathrm{m\,s^{-1}}$ suffit pour que le freinage devienne peu efficace.**

### Q18
#### Solution

Pour suivre la résonance, il faut imposer

$$\omega_L(t)=\frac{\omega_0}{1+v_z(t)/c}$$

**La fréquence doit augmenter** à mesure que les atomes ralentissent, jusqu'à la fréquence propre pour un arrêt complet. Cette rampe maintient un freinage efficace sur un paquet d'atomes sans champ magnétique. Elle exige un laser accordable rapidement sur une plage d'environ $v_i/\lambda_0\simeq3{,}8\times10^8\ \mathrm{Hz}$. À un instant donné, une seule classe étroite de vitesses est résonnante : il faut répéter ou synchroniser les balayages, ce qui convient moins bien à un jet continu.

**III.A.4) Utilisation de l'effet Zeeman**

### Q19
#### Solution

Un moment magnétique a pour unité $\mathrm{A\,m^2}$. Comme $\hbar/m_e$ a pour unité $\mathrm{m^2\,s^{-1}}$, le produit $|q_e|\hbar/m_e$ convient. L'analyse dimensionnelle donne cette échelle, non le facteur numérique de la définition exacte :

$$\boxed{\mu_B=\frac{|q_e|\hbar}{2m_e}}$$

**L'expérience de Stern et Gerlach** met en évidence la quantification de la projection du moment magnétique par la séparation d'un jet atomique dans un champ inhomogène.

### Q20
#### Solution

À résonance, $\mu_B B_z=\hbar[(1+v_z/c)\omega_L-\omega_0]$. La variation entre l'entrée à $v_i$ et l'arrêt vaut donc

$$\boxed{B_{z,f}-B_{z,i}=-\frac{\hbar\omega_L v_i}{\mu_B c}\simeq-\frac{h v_i}{\lambda_0\mu_B}}$$

Il faut une **diminution** de $2{,}75\times10^{-2}\ \mathrm T$, soit environ $275\ \mathrm G$.

### Q21
#### Solution

Jusqu'à l'arrêt, $v_z\,\mathrm dv_z/\mathrm dz=-a$. En intégrant à partir de $z_1$ et en retenant la racine positive,

$$\boxed{\vec v(z)=\sqrt{v_1^2-2a(z-z_1)}\,\vec e_z}$$

La position d'arrêt est $z_1+v_1^2/(2a)$.

### Q22
#### Solution

En reportant la vitesse de Q21 dans le champ résonnant de Q20,

$$\boxed{B_z(z)=b_0+b_1\sqrt{1-\beta(z-z_1)}}$$

avec

$$\begin{aligned}
b_0&=\frac{\hbar(\omega_L-\omega_0)}{\mu_B},\\
b_1&=\frac{\hbar\omega_L v_1}{\mu_B c},\\
\beta&=\frac{2a}{v_1^2}.
\end{aligned}$$

### Q23
#### Solution

Vu depuis le côté $+z$ en regardant vers l'enroulement, **un courant antihoraire produit sur l'axe un champ suivant $+z$ ; un courant horaire produit un champ suivant $-z$**. Il faut donc relever les signes des contributions dominantes dans les deux zones de la figure 3. Si le lobe du solénoïde est positif et celui de la bobine négatif, le courant y est respectivement antihoraire et horaire dans cette vue.

En assimilant le solénoïde à un solénoïde long de longueur $L_s$, et la bobine à $N_b$ spires circulaires proches, de rayon moyen $R_b$, on obtient les estimations

$$\boxed{N_s\sim\frac{L_s|B_s|}{\mu_0 I}}$$

$$\boxed{N_b\sim\frac{2R_b|B_b|}{\mu_0 I}}$$

$B_s$ est le champ intérieur représentatif du solénoïde, $B_b$ le champ propre de la bobine en son centre. On néglige les effets de bord du solénoïde et l'épaisseur de la bobine ; il faut isoler les contributions si elles se superposent. Avec $I=3{,}4\ \mathrm A$, **le profil signé et les cotes manquent dans l'extraction** : ni l'attribution graphique des sens ni les nombres de spires ne peuvent être lus sans hypothèse supplémentaire.

### Q24
#### Solution

**La bobine permet de corriger localement le champ en fin de ralentissement**, là où le profil idéal devient très pentu. Une contribution opposée à celle du solénoïde peut même faire passer $B_z$ par zéro sans imposer à tout le solénoïde un bobinage complexe. On peut ainsi mieux maîtriser le champ de sortie à proximité du piège.

### III.B — Le piège magnéto-optique

**III.B.1) Force exercée par les lasers en l'absence du champ magnétique**

### Q25
#### Solution

Les désaccords vus par l'atome sont $\delta_+=\Delta-V$ et $\delta_-=\Delta+V$. Les **projections signées** sont

$$\boxed{F_+=\frac{F_{\max}}{1+(\Delta-V)^2}}$$

$$\boxed{F_-=-\frac{F_{\max}}{1+(\Delta+V)^2}}$$

### Q26
#### Solution

La somme s'écrit

$$\frac{F_x}{F_{\max}}=\frac{4\Delta V}{[1+(\Delta-V)^2][1+(\Delta+V)^2]}$$

Pour $\Delta=1$, les points suivants définissent l'allure des trois courbes sur les mêmes axes ; toutes tendent vers zéro aux deux infinis.

| $V$ | $-2$ | $-1$ | $0$ | $1$ | $2$ |
|---|---:|---:|---:|---:|---:|
| $F_+/F_{\max}$ | $0{,}1$ | $0{,}2$ | $0{,}5$ | $1$ | $0{,}5$ |
| $F_-/F_{\max}$ | $-0{,}5$ | $-1$ | $-0{,}5$ | $-0{,}2$ | $-0{,}1$ |
| $F_x/F_{\max}$ | $-0{,}4$ | $-0{,}8$ | $0$ | $0{,}8$ | $0{,}4$ |

Les deux premières courbes sont des lorentziennes de signes opposés ; la somme, impaire, vaut $4V/(V^4+4)$ en unités de $F_{\max}$. Elle accélère les atomes pour $\Delta=1$. Pour freiner, il faut $F_xV<0$, donc **$\Delta<0$, soit $\omega_L<\omega_0$** (désaccord vers le rouge).

### Q27
#### Solution

Au premier ordre en $V$, on remplace le dénominateur de la somme de Q26 par $(1+\Delta^2)^2$. Ainsi $F_x\simeq-\alpha V$, avec

$$\boxed{\alpha=-\frac{4\Delta F_{\max}}{(1+\Delta^2)^2}}$$

$\alpha$ est positif pour le désaccord rouge et a ici la dimension d'une force, car $V$ est sans dimension.

**III.B.2) Force exercée par les lasers en présence du champ magnétique**

### Q28
#### Solution

Par symétrie de révolution, le champ sur l'axe est axial. Notons $f(u)$ le champ axial positif d'une bobine à la distance algébrique $u$ de son centre : $f$ est paire et décroît pour $u>0$. Pour les deux bobines identiques en $-d$ et $+d$, avec la convention de courant du sujet (champ vers $+x$ pour celle de gauche),

$$B_x(x)=f(x+d)-f(x-d)$$

Ce champ est impair et sa dérivée en zéro est $2f'(d)<0$. Avec $B'=-2f'(d)$, **au premier ordre**,

$$\boxed{\vec B(x,0,0)\simeq-B'x\,\vec e_x}$$

### Q29
#### Solution

Le terme Zeeman s'ajoute au terme de vitesse dans $\delta_\pm=\Delta\mp V_{\mathrm{eff}}$. Il faut remplacer $V$ par

$$\boxed{V_{\mathrm{eff}}=V+\frac{2m\mu_B B_x}{\hbar\Gamma}=V-\frac{2m\mu_B B'}{\hbar\Gamma}x}$$

Près de l'origine, $F_x\simeq-\alpha V_{\mathrm{eff}}$ avec $\alpha>0$ pour un laser désaccordé vers le rouge. À vitesse nulle, le coefficient de $x$ dans $F_x$ a le signe de $m$. **Il faut $m<0$ pour obtenir un rappel.**

### Q30
#### Solution

À $T_P=10^{-4}\ \mathrm K$, on trouve $\Lambda_{T_P}\simeq1{,}87\times10^{-8}\ \mathrm m$, d'où

$$\boxed{\mathcal D_P=n_P^\star\left(\frac{h}{\sqrt{2\pi M k_BT_P}}\right)^3\simeq1{,}3\times10^{-7}}$$

## Partie IV — Le refroidissement évaporatif et la condensation de Bose-Einstein

### IV.A — Le piège magnétique

**IV.A.1) Champ quadrupolaire créé par les quatre fils**

### Q31
#### Solution

Les symétries du fil infini rendent le champ orthoradial, de norme constante sur tout cercle coaxial de rayon $\rho_1$. Le théorème d'Ampère donne $2\pi\rho_1 B_{\varphi_1}=\mu_0I$. Hors du fil,

$$\boxed{\vec B_1=\frac{\mu_0 I}{2\pi\rho_1}\,\vec e_{\varphi_1}}$$

Le sens de $\vec e_{\varphi_1}$ est celui de la règle de la main droite autour de $+Oz$.

### Q32
#### Solution

Le vecteur radial issu de l'axe du fil a pour composantes $(x+D,y,0)$. En faisant son produit vectoriel à gauche par $\vec e_z$, on obtient la direction orthoradiale. Avec le scalaire $B_1=2\mu_0 I/(\pi D)$,

$$\vec B_1=\frac{B_1}{4}\frac{-y'\vec e_x+(1+x')\vec e_y}{(1+x')^2+y'^2}$$

L'inverse du dénominateur vaut $1-2x'$ au premier ordre. Donc

$$\boxed{\vec B_1\simeq\frac{B_1}{4}\left[-y'\vec e_x+(1-x')\vec e_y\right]}$$

### Q33
#### Solution

Pour le fil en $x=D$, le même développement donne $\vec B_2\simeq (B_1/4)[-y'\vec e_x-(1+x')\vec e_y]$. Les termes constants s'annulent dans la somme :

$$\boxed{\vec B_1+\vec B_2\simeq-\frac{B_1}{2}(y'\vec e_x+x'\vec e_y)}$$

### Q34
#### Solution

Le champ linéaire de Q33 est dirigé vers $O$ sur la diagonale $y=x$ et à l'opposé de $O$ sur la diagonale $y=-x$, avec le même gradient en valeur absolue. Un quart de tour de la paire de fils échange ces diagonales et change donc le signe de ce champ. Dans la seconde paire, sur $Oy$, les courants sont en outre inversés : ce second changement de signe rétablit le champ précédent. **Les deux paires s'ajoutent** :

$$\boxed{\vec B_{\mathrm{fils}}\simeq-B_1(y'\vec e_x+x'\vec e_y)}$$

**IV.A.2) Interaction dipôle-champ**

### Q35
#### Solution

À une constante additive près, l'énergie potentielle du dipôle est

$$\boxed{\mathcal E=-\vec{\mathcal M}\cdot\vec B}$$

### Q36
#### Solution

À position fixée, $\mathcal E=-\mathcal M B\cos\theta$ est minimale pour $\theta=0$ : **le dipôle stable est parallèle au champ, de même sens**. S'il conserve cette orientation, son potentiel de translation est $-\mathcal M B$. Or les coefficients quadratiques de $B$ sont positifs : $O$ est un minimum de $B$, donc un maximum du potentiel. **Ce dipôle classique n'est pas piégé au voisinage de $O$.**

### Q37
#### Solution

Pour être piégeant, le sous-niveau doit avoir $\mu_{\mathrm{eff}}=-m_Fg_F\mu_B>0$. On identifie la partie quadratique de $\mu_{\mathrm{eff}}B$ au potentiel $M[\omega_r^2(x^2+y^2)+\omega_z^2z^2]/2$. D'où

$$\boxed{\omega_z=\sqrt{\frac{2\mu_{\mathrm{eff}}B''}{M z_0^2}}}$$

$$\boxed{\omega_r=\sqrt{\frac{\mu_{\mathrm{eff}}}{M}\left(\frac{B_1^2}{B_0D^2}-\frac{B''}{z_0^2}\right)}}$$

### IV.B — Le refroidissement évaporatif

### Q38
#### Solution

L'énergie initiale se partage entre l'énergie des atomes restants et celle des atomes évacués. Après division par $k_B$,

$$\boxed{3N_0T_0=3N_1T_1+(N_0-N_1)\eta T_0}$$

### Q39
#### Solution

Avec $\mathrm dN<0$, la variation d'énergie du nuage restant est $\mathrm d(3Nk_BT)=\eta k_BT\,\mathrm dN$. En développant la différentielle,

$$\boxed{\frac{\mathrm dT}{T}=\frac{\eta-3}{3}\frac{\mathrm dN}{N}}$$

### Q40
#### Solution

Dans chaque direction d'un piège harmonique, l'extension thermique est de l'ordre de $\sqrt{k_BT/(M\omega_i^2)}$. Quand $T$ diminue, les trois extensions diminuent ; le volume caractéristique varie comme $T^{3/2}$. **À nombre d'atomes fixé, le nuage se resserre et sa densité centrale augmente.**

### Q41
#### Solution

Comme $\Lambda_T^3\propto T^{-3/2}$ et $n_0^\star\propto NT^{-3/2}$, on a $\mathcal D_0\propto NT^{-3}$. Par Q39,

$$\frac{\mathrm d\mathcal D_0}{\mathcal D_0}=(4-\eta)\frac{\mathrm dN}{N}$$

Puisque $\mathrm dN<0$, **le seuil est $4$ : il faut strictement $\eta>4$ pour une augmentation**. À $\eta=4$, $\mathcal D_0$ reste constante.

### Q42
#### Solution

En intégrant à $\eta$ constant à partir de l'état avant évaporation,

$$\boxed{\mathcal D_0(t)=\mathcal D_P\left(\frac{N(t)}{N_P}\right)^{4-\eta}}$$

À fraction restante fixée strictement entre zéro et un, le gain formel diverge lorsque $\eta\to\infty$. Réciproquement, une perte relative de plus en plus faible suffit pour un gain fixé. **Ce n'est pas un gain infini à temps fixé** : les atomes assez énergétiques pour être évacués deviennent extrêmement rares, et la loi ne donne pas la cinétique d'évaporation.

### Q43
#### Solution

À $2\times10^{-8}\ \mathrm K$, $\Lambda_T\simeq1{,}32\times10^{-6}\ \mathrm m$. On en déduit

$$\boxed{\mathcal D_0=n_0^\star\Lambda_T^3\simeq1{,}2}$$

C'est l'ordre de grandeur de la dégénérescence quantique, mais la valeur est encore inférieure à $2{,}612$.

### IV.C — Preuve expérimentale de la Condensation de Bose-Einstein

### Q44
#### Solution

Après coupure du piège, en vol libre, $\vec r(\tau)=\vec r(0)+\tau\vec v(0)$. Si $\tau\sigma_{v_i}\gg\sigma_{i,0}$ dans les directions observées, la position finale divisée par $\tau$ reproduit la vitesse initiale, à la taille initiale près. **L'image donne alors la distribution des vitesses projetée sur le plan de la caméra**, après changement d'échelle.

Pour le nuage thermique à $39{,}516\ \mathrm{MHz}$, $M\sigma_{v_x}^2=k_BT$. Si $\sigma_{\mathrm{im}}$ est la largeur quadratique moyenne de la densité projetée suivant $x$, il vient

$$\boxed{T\simeq\frac{M}{k_B}\left(\frac{\sigma_{\mathrm{im}}}{\tau}\right)^2}$$

Avec $\tau=22\ \mathrm{ms}$ et $f=\sigma_{\mathrm{im}}/(0{,}75\ \mathrm{mm})$, on obtient **$T\simeq1{,}2\times10^{-5}f^2\ \mathrm K$**. Les $0{,}75\ \mathrm{mm}$ sont la largeur du cadre, non celle du nuage. Sans la première image, la fraction $f$, et donc l'ordre de grandeur expérimental de $T$, ne sont pas déterminés.

### Q45
#### Solution

Pour une coordonnée $i$ et l'impulsion conjuguée $p_i$, les écarts-types vérifient

$$\boxed{\sigma_i\sigma_{p_i}\geq\frac{\hbar}{2}}$$

Dans le modèle du condensat harmonique du sujet, l'égalité est réalisée. Pour l'état fondamental centré, minimiser $\hbar^2/(8M\sigma_i^2)+M\omega_i^2\sigma_i^2/2$ donne $\sigma_{i,0}^2=\hbar/(2M\omega_i)$. La variance de vitesse vaut alors $\hbar\omega_i/(2M)$. L'état initial étant stationnaire, la covariance symétrisée position-vitesse est nulle ; l'expansion balistique donne

$$\sigma_i^2(\tau)=\frac{\hbar}{2M\omega_i}(1+\omega_i^2\tau^2)$$

Notons $r$ une direction transverse. Puisque $\omega_r>\omega_z$, le nuage est plus étroit suivant $r$ à temps court, mais plus large suivant $r$ à temps long. **Le grand axe de l'image passe de la direction axiale à la direction transverse : l'ellipticité s'inverse.**

Pour un nuage thermique classique à l'équilibre, l'équipartition donne une même variance de vitesse $k_BT/M$ dans toutes les directions, indépendante de la position. Ainsi,

$$\sigma_{i,\mathrm{th}}^2(\tau)=\frac{k_BT}{M}\left(\frac{1}{\omega_i^2}+\tau^2\right)$$

La largeur transverse reste inférieure à la largeur axiale et leur rapport tend vers un. **Le nuage thermique s'arrondit sans inversion.**

## Bilan

La grandeur décisive est $n^\star\Lambda_T^3$, non la seule température. La mélasse transverse collimate le jet ; la compensation Zeeman prolonge le freinage ; le piège magnéto-optique ajoute un rappel au frottement optique. Dans le piège magnétique, l'évaporation avec $\eta>4$ augmente la densité dans l'espace des phases malgré les pertes d'atomes. L'expansion après libération permet enfin de distinguer, dans le modèle étudié, le condensat anisotrope du nuage thermique.
