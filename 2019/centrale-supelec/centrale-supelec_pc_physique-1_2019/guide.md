# Centrale-Supélec PC — Physique 1 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Pourquoi ne suffit-il pas de ralentir les atomes d'un four pour obtenir un condensat ? L'épreuve fait suivre deux grandeurs : la distance entre voisins, réglée par la densité, et l'extension quantique d'un atome, réglée par la température. C'est leur comparaison qui permet de juger chaque étape de l'expérience.

- **I, Q1 à Q4** : construire le critère de condensation à partir des échelles thermiques.
- **II, Q5 à Q9** : distinguer la vitesse longitudinale du jet, qui assure le transport des atomes, et les vitesses transverses, que l'on veut amortir.
- **III, Q10 à Q30** : passer de la résonance d'un oscillateur à la force d'un laser, puis combiner effets Doppler et Zeeman pour ralentir et piéger.
- **IV, Q31 à Q45** : construire un minimum de champ non nul, choisir un état atomique piégeant, faire le bilan énergétique de l'évaporation et interpréter une image après expansion.

**Organisation possible des 4 h** : 35 min pour I et II, 1 h 45 pour III, 1 h 25 pour IV et 15 min de relecture. Les questions de signes en III et les développements de champ en IV demandent davantage d'attention que les applications numériques. Q30, Q35 et Q38 à Q43 peuvent se traiter sans avoir terminé les calculs de champ. La calculatrice est autorisée. Dans la source fournie, la courbe de la figure 3 et les images d'absorption ne sont pas mesurables ; on donnera les relations permettant d'exploiter les originaux.

## Partie I — Le critère de condensation

L'analyse dimensionnelle fournit une échelle de vitesse ; la relation de de Broglie la transforme en une échelle de longueur. Le facteur numérique de la longueur thermique, lui, est fixé par l'énoncé.

### Q1
> [!INDICATION]
> Quelle combinaison de $k_B$ et de $T$ peut-on comparer à une énergie cinétique ?

#### Solution

$k_B$ s'exprime en joules par kelvin. Il faut donc regrouper $k_B$ et $T$ en $k_BT$ pour éliminer la dimension de température. En divisant une énergie par une masse, on obtient des $\mathrm{m^2\,s^{-2}}$. Une vitesse convenable est donc

$$\boxed{V_T=\sqrt{\frac{k_BT}{M}}}$$

Aucun facteur tel que $\sqrt{2}$ ou $\sqrt{3}$ ne peut être déterminé par cette méthode : il dépendrait du choix d'une vitesse particulière dans la distribution.

### Q2
> [!INDICATION]
> Dans la relation de de Broglie, introduire l'impulsion caractéristique d'un atome animé d'une vitesse thermique.

#### Solution

À la vitesse construite en Q1 correspond $p_T=MV_T=\sqrt{Mk_BT}$. Un atome ayant exactement cette impulsion aurait pour longueur d'onde $\lambda_{\mathrm{dB}}=h/p_T$. La définition du sujet s'écrit donc

$$\boxed{\Lambda_T=\frac{\lambda_{\mathrm{dB}}(p_T)}{\sqrt{2\pi}}}$$

Le gaz contient toute une distribution d'impulsions. « Thermique » indique que l'on caractérise cette distribution par une seule échelle, et non que tous les atomes ont la même longueur d'onde.

### Q3
> [!INDICATION]
> Attribuer à chaque atome un volume moyen, puis comparer la taille de ce volume à celle d'un paquet d'ondes.

#### Solution

Le volume disponible par atome est $1/n^\star$. Son arête caractéristique est $d=(n^\star)^{-1/3}$. D'un autre côté, le volume occupé par un paquet d'ondes est de l'ordre de $\Lambda_T^3$. Leur rapport vaut

$$\mathcal D=n^\star\Lambda_T^3=\left(\frac{\Lambda_T}{d}\right)^3$$

Lorsque ce rapport est très petit, les paquets d'ondes sont en général bien séparés. **Lorsqu'il approche l'unité, ils se recouvrent** : attribuer à chaque particule identique une trajectoire discernable n'est plus une bonne description du gaz. Pour les bosons, il faut alors tenir compte de la possibilité d'occupation collective d'un même état.

> [!METHODE]
> Le produit « densité × volume » s'interprète comme un nombre de particules. Ici, c'est le nombre typique d'atomes dans un volume d'extension quantique.

### Q4
> [!INDICATION]
> Au seuil, commencer par isoler la longueur thermique critique. La température varie ensuite comme l'inverse du carré de cette longueur.

#### Solution

La condition de seuil impose $\Lambda_{T_c}=(\mathcal D_c/n^\star)^{1/3}$. D'autre part la définition de $\Lambda_T$ donne $T\Lambda_T^2=h^2/(2\pi Mk_B)$. En combinant ces relations,

$$\boxed{T_c=\frac{h^2}{2\pi M k_B}\left(\frac{n^\star}{\mathcal D_c}\right)^{2/3}}$$

Pour le rubidium 87, le facteur $h^2/(2\pi Mk_B)$ vaut environ $3{,}50\times10^{-20}\ \mathrm{K\,m^2}$. Avec la densité indiquée et $\mathcal D_c=2{,}612$, on obtient **$T_c\simeq8{,}6\times10^{-8}\ \mathrm K$**. Le sens de variation est cohérent : un gaz plus dense peut condenser à une température plus élevée.

## Partie II — Du four à la mélasse transverse

Le four fixe l'échelle de vitesse. Les lasers transverses ont une autre fonction : réduire la divergence sans arrêter les atomes qui doivent atteindre la cellule.

### II.A — Le four

### Q5
> [!INDICATION]
> Relier l'énergie cinétique moyenne à la température absolue du four. Seul un ordre de grandeur est demandé pour les atomes sortants.

#### Solution

Les trois degrés de liberté de translation contribuent chacun pour $k_BT_F/2$ à l'énergie cinétique moyenne dans le four. Il s'ensuit

$$v_{\mathrm{qm}}=\sqrt{\langle v^2\rangle}=\sqrt{\frac{3k_BT_F}{M}}$$

On doit convertir $130\ ^\circ\mathrm C$ en $403\ \mathrm K$. Il vient $v_{\mathrm{qm}}\simeq339\ \mathrm{m\,s^{-1}}$. Les atomes rapides atteignent plus souvent le trou de sortie ; la distribution des atomes sortants n'est ainsi pas tout à fait celle du gaz intérieur. On retient **une vitesse de quelques $10^2\ \mathrm{m\,s^{-1}}$**, sans identifier les deux moyennes.

### Q6
> [!INDICATION]
> Écrire la loi des gaz parfaits en nombre d'atomes, et choisir la pression correspondant au lieu demandé.

#### Solution

Dans le four, la vapeur est à la pression de vapeur saturante, de l'ordre de $0{,}1\ \mathrm{Pa}$. La loi du gaz parfait $p\mathcal V=Nk_BT_F$ donne

$$n_F^\star=\frac{p_{\mathrm{sat}}}{k_BT_F}\simeq1{,}8\times10^{19}\ \mathrm{m^{-3}}$$

Avec la même température, $\Lambda_{T_F}=h/\sqrt{2\pi Mk_BT_F}\simeq9{,}3\times10^{-12}\ \mathrm m$. Finalement,

$$\boxed{\mathcal D_F=n_F^\star\Lambda_{T_F}^3\simeq1{,}5\times10^{-14}}$$

La densité est du même ordre que celle envisagée en Q4, mais la longueur thermique est beaucoup trop petite pour permettre le recouvrement.

> [!PIEGE]
> La pression résiduelle d'ultravide se rapporte à l'enceinte pompée ; ce n'est pas la pression de la vapeur saturante dans le four.

### II.B — La mélasse optique transverse

### Q7
> [!INDICATION]
> Projeter la deuxième loi de Newton. Pour identifier le temps caractéristique, normaliser le coefficient de la dérivée.

#### Solution

La force suivant $x$ est $-\alpha v_x$. Pour un atome de masse $M$,

$$M\frac{\mathrm dv_x}{\mathrm dt}=-\alpha v_x$$

On reconnaît une relaxation exponentielle : $v_x(t)=v_x(0)e^{-t/\tau}$, avec

$$\boxed{\tau=\frac M\alpha\simeq4{,}8\times10^{-5}\ \mathrm s}$$

Le quotient d'une masse par des $\mathrm{kg\,s^{-1}}$ est bien un temps. La même équation vaut pour $v_y$, mais pas pour $v_z$.

### Q8
> [!INDICATION]
> Pour combien de constantes de temps un atome reste-t-il éclairé ? Utiliser la composante de vitesse qui lui fait traverser la mélasse.

#### Solution

La force n'a pas de composante suivant $z$. Pour un atome assez bien dirigé selon l'axe du jet, on peut prendre $v_z\simeq300\ \mathrm{m\,s^{-1}}$ comme vitesse représentative. Dans les $6\ \mathrm{cm}$ éclairés, l'interaction dure alors $t_L=L/v_z\simeq2{,}0\times10^{-4}\ \mathrm s$. La fraction résiduelle pour chacune des composantes transverses vaut environ

$$\exp(-t_L/\tau)\simeq\exp(-4{,}1)\simeq0{,}016$$

**Les composantes transverses sont fortement atténuées, sans être rigoureusement nulles.** L'angle d'un atome avec l'axe diminue tandis que sa vitesse longitudinale est conservée. L'atténuation est moindre pour les atomes plus rapides suivant $z$.

### Q9
> [!INDICATION]
> Compter les particules qui traversent une unité de surface pendant un court intervalle de temps.

#### Solution

Les atomes de vitesse $v_z$ qui peuvent traverser une surface perpendiculaire à $Oz$ pendant $\mathrm dt$ sont initialement dans une tranche d'épaisseur $v_z\,\mathrm dt$. En sommant les classes de vitesse, on obtient $j=n_J^\star\langle v_z\rangle$. Ainsi,

$$n_J^\star=\frac{j}{\langle v_z\rangle}\simeq\frac{4\times10^{14}}{300}\ \mathrm{m^{-3}}$$

Soit **$n_J^\star\sim10^{12}\ \mathrm{m^{-3}}$**. Il ne faut pas diviser par la vitesse transverse amortie : le courant mesuré est celui du jet sortant.

## Partie III — Le ralentisseur et le piège magnéto-optique

La force exercée par un laser dépend ici de son **désaccord dans le référentiel de l'atome**. On étudie d'abord la largeur de la résonance, puis deux façons d'en tirer parti : suivre la résonance pour freiner un jet, ou déséquilibrer deux forces opposées pour piéger un atome.

### III.A — Interaction entre les atomes et les photons du laser ralentisseur

**III.A.1) Champ électrique du laser ralentisseur**

### Q10
> [!INDICATION]
> Un faisceau de largeur finie diffracte. Estimer son angle de divergence à partir de la longueur d'onde et du diamètre.

> [!INDICATION]
> Traduire « faible divergence sur la longueur utile » en comparant l'étalement transversal au rayon initial du faisceau.

#### Solution

Avec $w_0\simeq3\ \mathrm{mm}$ et $\lambda_0\simeq780\ \mathrm{nm}$, la dimension transverse est grande devant la longueur d'onde. La diffraction donne un demi-angle de l'ordre de

$$\theta\sim\frac{\lambda_0}{2w_0}\sim10^{-4}\ \mathrm{rad}$$

L'étalement sur la longueur $L$ est négligeable devant $w_0$ si $L\ll w_0/\theta$. Cette longueur limite est de l'ordre de quelques dizaines de mètres.

Pour situer l'échelle de l'expérience sans attribuer de cote à la figure 3, estimons une longueur de freinage. Chaque absorption enlève au jet une impulsion longitudinale $h/\lambda_0$, l'émission spontanée étant de contribution moyenne nulle. À la cadence maximale $\Gamma/2$, la longueur nécessaire pour arrêter un atome de vitesse $v$ à décélération constante serait

$$L_{\mathrm{id}}=\frac{Mv^2\lambda_0}{h\Gamma}\simeq0{,}42\ \mathrm m\qquad (v=300\ \mathrm{m\,s^{-1}})$$

Sur une longueur de cet ordre, **la propagation est quasi parallèle et l'on peut prendre une onde plane sur la région du jet éclairée**. $L_{\mathrm{id}}$ est une échelle de comparaison, non une mesure du dispositif. Cette approximation de phase n'impose pas une intensité uniforme jusqu'aux bords du faisceau.

### Q11
> [!INDICATION]
> Séparer les deux informations vectorielles : direction de propagation et direction de polarisation.

#### Solution

La phase d'une onde progressive s'écrit $\omega t-\vec k\cdot\vec r+\varphi$. Ici $\vec k=-k\vec e_z$, alors que $\vec E$ est porté par $\vec e_x$. En choisissant l'origine des temps,

$$\boxed{\vec E(z,t)=E_0\cos(\omega t+kz)\,\vec e_x}$$

À phase constante, $z$ doit diminuer si $t$ augmente : la propagation a bien lieu vers $-z$.

**III.A.2) Modèle de l'électron élastiquement lié**

### Q12
> [!INDICATION]
> Utiliser l'énergie d'un photon pour la partie optique. Pour la partie mécanique, comparer l'équation de l'électron à la forme canonique d'un oscillateur amorti.

#### Solution

À résonance, l'énergie du photon est la différence d'énergie entre les niveaux. On convertit $1{,}59\ \mathrm{eV}$ en $2{,}54\times10^{-19}\ \mathrm J$, d'où

$$\lambda_{\mathrm{res}}=\frac{hc}{\Delta\mathcal E_0}\simeq782\ \mathrm{nm}$$

Pour un oscillateur amorti, on définit $Q$ en écrivant le coefficient de $\dot x$ sous la forme $\omega_0/Q$. Ici $\omega_0=\Delta\mathcal E_0/\hbar\simeq2{,}41\times10^{15}\ \mathrm{rad\,s^{-1}}$ ; par identification,

$$\boxed{Q=\frac{\omega_0}{\Gamma}\simeq6{,}5\times10^7}$$

Ce nombre très élevé signifie que la bande de résonance est très étroite comparée à la pulsation optique.

> [!PIEGE]
> Dans l'énergie du photon, utiliser soit $h\nu$, soit $\hbar\omega$. Employer $h\omega$ introduirait un facteur $2\pi$.

### Q13
> [!INDICATION]
> Chercher une solution forcée à la pulsation d'excitation en notation complexe ; l'amplitude réelle demandée est un module.

#### Solution

Posons $x(t)=\operatorname{Re}(\underline X e^{\mathrm i\omega t})$. L'équation en régime établi devient

$$(\omega_0^2-\omega^2+\mathrm i\Gamma\omega)\underline X=\frac{q_eE_0}{m_e}e^{\mathrm i\varphi_0}$$

Le module de l'exponentielle de phase vaut un. Le signe de la charge intervient dans la phase de la réponse, pas dans l'amplitude :

$$\boxed{X(\omega)=\frac{|q_e|E_0}{m_e\sqrt{(\omega_0^2-\omega^2)^2+\Gamma^2\omega^2}}}$$

### Q14
> [!INDICATION]
> Maximiser l'amplitude revient à minimiser une expression polynomiale : il n'est pas utile de dériver la racine carrée.

> [!INDICATION]
> Pour l'application numérique de l'écart relatif, développer la racine plutôt que soustraire deux nombres presque égaux.

#### Solution

Notons $D(\omega)=(\omega_0^2-\omega^2)^2+\Gamma^2\omega^2$. Sa dérivée est

$$D'(\omega)=2\omega[2(\omega^2-\omega_0^2)+\Gamma^2]$$

La racine strictement positive existe car $\Gamma^2<2\omega_0^2$. C'est un minimum de $D$, donc un maximum du déplacement :

$$\boxed{\omega_r=\omega_0\sqrt{1-\frac{1}{2Q^2}}}$$

Ainsi $\omega_r$ est légèrement inférieure à $\omega_0$. En utilisant $\sqrt{1-u}\simeq1-u/2$, on obtient

$$\frac{\omega_0-\omega_r}{\omega_0}\simeq\frac{1}{4Q^2}\simeq5{,}9\times10^{-17}$$

L'écart relatif est beaucoup plus petit que la largeur relative de la transition, de l'ordre de $1/Q$. On peut centrer le pic en $\omega_0$ dans la suite.

### Q15
> [!INDICATION]
> À quelle valeur du désaccord le dénominateur de l'expression approchée est-il minimal ?

#### Solution

Le maximum de la réponse approchée $X_{\max}/\sqrt{1+\delta^2}$ est atteint à désaccord nul. **$X_{\max}$ représente l'amplitude maximale des oscillations forcées.** Dans l'approximation où l'on assimile $\omega_r$ à $\omega_0$, Q13 donne

$$X_{\max}\simeq\frac{|q_e|E_0}{m_e\Gamma\omega_0}$$

Il s'agit d'une amplitude de déplacement, et non d'une valeur efficace ou d'une puissance.

### Q16
> [!INDICATION]
> Faire un bilan de puissance sur l'oscillateur pendant une période entière.

> [!INDICATION]
> Il est plus simple de calculer la puissance du frottement que de chercher le déphasage du déplacement par rapport au champ.

#### Solution

On multiplie l'équation de l'électron par $m_e\dot x$. Le terme d'inertie et le terme de rappel forment la dérivée de l'énergie mécanique :

$$\frac{\mathrm d}{\mathrm dt}\left(\frac{m_e\dot x^2}{2}+\frac{m_e\omega_0^2x^2}{2}\right)=q_e E(t)\dot x-m_e\Gamma\dot x^2$$

L'énergie reprend la même valeur après une période. Sa dérivée a donc une moyenne nulle : la puissance électrique reçue compense exactement la puissance dissipée. Pour un déplacement sinusoïdal d'amplitude $X$, la vitesse a pour amplitude $\omega X$. On en déduit

$$P=m_e\Gamma\langle\dot x^2\rangle=\frac{m_e\Gamma}{2}\omega^2X^2$$

Sur la bande étroite de résonance, la variation relative de $\omega^2$ est négligeable, contrairement à celle de $X^2$. Avec la réponse approchée donnée par l'énoncé,

$$\boxed{P(\delta)\simeq\frac{P_{\max}}{1+\delta^2}}$$

Au centre, $P_{\max}=m_e\Gamma\omega_0^2X^2(\omega_0)/2$, soit **$P_{\max}=q_e^2E_0^2/(2m_e\Gamma)$**.

**III.A.3) Expression de la force hors résonance**

### Q17
> [!INDICATION]
> Repérer le centre, la demi-hauteur et les ailes de la courbe. Puis soustraire le désaccord à la vitesse initiale de celui à la vitesse cherchée.

#### Solution

L'allure est celle d'un pic symétrique, sans changement de signe. Voici des points du tracé, avec $F\to0$ lorsque $|\delta|\to\infty$ :

| $\delta$ | $-2$ | $-1$ | $0$ | $1$ | $2$ |
|---|---:|---:|---:|---:|---:|
| $F/F_{\max}$ | $0{,}2$ | $0{,}5$ | $1$ | $0{,}5$ | $0{,}2$ |

Le laser est résonnant à $v_i=300\ \mathrm{m\,s^{-1}}$, ce qui fixe $(1+v_i/c)\omega_L=\omega_0$. On peut éliminer la pulsation propre dans le désaccord :

$$\delta(v_z)=\frac{2\omega_L}{\Gamma c}(v_z-v_i)$$

La condition $F=F_{\max}/5$ donne deux racines, $\delta=\pm2$. L'atome ralentit : la vitesse cherchée est celle correspondant au désaccord négatif. Ainsi,

$$\boxed{v'_z=v_i-\frac{\Gamma c}{\omega_L}\simeq v_i-\frac{\Gamma\lambda_0}{2\pi}\simeq295{,}4\ \mathrm{m\,s^{-1}}}$$

L'autre racine est du côté des vitesses supérieures à $v_i$. Le résultat explique pourquoi le simple éclairage par un laser fixe ne suffit pas : la force a déjà perdu $80\,\%$ de sa valeur après moins de $5\ \mathrm{m\,s^{-1}}$ de ralentissement.

### Q18
> [!INDICATION]
> Pendant que la vitesse diminue, c'est la pulsation vue par l'atome qui doit rester constante, non celle mesurée dans le laboratoire.

#### Solution

Le laser se propage contre le jet : l'atome voit une pulsation plus élevée que la pulsation de laboratoire. Pour imposer $\omega=\omega_0$ pendant tout le mouvement, on règle

$$\omega_L(t)=\frac{\omega_0}{1+v_z(t)/c}$$

Quand l'atome ralentit, le décalage Doppler diminue. **Il faut balayer la fréquence du laser vers les valeurs croissantes.** Pour $v_z\ll c$, la rampe est pratiquement linéaire si la décélération est constante. Sa plage en fréquence ordinaire est de l'ordre de $v_i/\lambda_0$, soit $385\ \mathrm{MHz}$ pour un arrêt à partir de $300\ \mathrm{m\,s^{-1}}$.

Cette méthode dispense du profil de champ magnétique et permet d'adapter la rampe à un paquet incident. En revanche, deux atomes entrés à des instants différents ne sont généralement pas au même stade du ralentissement. Un unique réglage instantané ne les suit pas tous deux ; le procédé requiert un balayage rapide et convient surtout à un fonctionnement par paquets.

**III.A.4) Utilisation de l'effet Zeeman**

### Q19
> [!INDICATION]
> Exprimer l'unité d'un moment magnétique comme celle d'un courant multiplié par une aire.

#### Solution

La charge $|q_e|$ apporte des ampères-secondes. Pour obtenir des ampères-mètres carrés, il reste à construire une quantité en $\mathrm{m^2\,s^{-1}}$. C'est précisément l'unité de $\hbar/m_e$. Ainsi,

$$\mu_B\sim\frac{|q_e|\hbar}{m_e}$$

Le facteur $1/2$ dans la définition exacte $\mu_B=|q_e|\hbar/(2m_e)$ ne résulte pas de l'analyse dimensionnelle. **Stern et Gerlach** ont fait traverser à un jet d'atomes d'argent un champ magnétique non uniforme : la séparation en faisceaux distincts révèle des projections discrètes du moment magnétique, et non une distribution continue d'orientations mesurées.

### Q20
> [!INDICATION]
> Écrire la condition de résonance aux deux extrémités du trajet. Leur différence élimine la valeur absolue du désaccord du laser.

#### Solution

Le champ décale la **transition**, tandis que l'effet Doppler décale la **pulsation reçue**. Le freinage maximal demande l'égalité des deux pulsations :

$$\left(1+\frac{v_z}{c}\right)\omega_L=\omega_0+\frac{\mu_B B_z}{\hbar}$$

Lorsque $v_z$ passe de $v_i$ à zéro à laser fixe, le membre de gauche diminue. Le champ algébrique doit donc diminuer lui aussi. Par soustraction,

$$\Delta B_z=-\frac{\hbar\omega_L}{\mu_B c}v_i$$

Ici $\hbar\omega_L/c\simeq h/\lambda_0$ est l'impulsion d'un photon. Numériquement,

$$\boxed{\Delta B_z\simeq-2{,}75\times10^{-2}\ \mathrm T\simeq-275\ \mathrm G}$$

Cette valeur renseigne sur une **différence** de champ ; le champ final n'est pas nécessairement nul.

### Q21
> [!INDICATION]
> On cherche la vitesse en fonction de la position. Transformer la dérivée par rapport au temps avant d'intégrer.

#### Solution

Avant l'arrêt, $z$ croît avec le temps, et la dérivation en chaîne donne

$$\frac{\mathrm dv_z}{\mathrm dt}=v_z\frac{\mathrm dv_z}{\mathrm dz}=-a$$

L'intégration de $v_z\,\mathrm dv_z=-a\,\mathrm dz$ entre l'entrée et la position courante fixe la constante d'intégration par $v_z(z_1)=v_1$. On en tire

$$\boxed{v_z(z)=\sqrt{v_1^2-2a(z-z_1)}}$$

Le mouvement est suivant $+\vec e_z$ jusqu'à $z=z_1+v_1^2/(2a)$. Le modèle de freinage jusqu'à l'arrêt ne se prolonge pas au-delà en conservant cette expression.

### Q22
> [!INDICATION]
> Isoler le champ dans la condition de résonance, puis factoriser $v_1$ dans la vitesse de Q21.

#### Solution

À une vitesse donnée correspond un champ résonnant affine en $v_z$ :

$$B_z=\frac{\hbar}{\mu_B}(\omega_L-\omega_0)+\frac{\hbar\omega_L}{\mu_B c}v_z$$

En insérant Q21, on obtient bien $B_z(z)=b_0+b_1\sqrt{1-\beta(z-z_1)}$, avec

$$\begin{aligned}
\boxed{b_0=\frac{\hbar(\omega_L-\omega_0)}{\mu_B}}&\,,\\
\boxed{b_1=\frac{\hbar\omega_L v_1}{\mu_B c}}&\,,\\
\boxed{\beta=\frac{2a}{v_1^2}}&\,.
\end{aligned}$$

$b_0$ est le champ à l'arrêt, $b_1$ l'excès de champ nécessaire à l'entrée. L'inverse de $\beta$ est la distance de freinage. Un atome entrant plus tard mais à la même vitesse rencontre le même profil : le rôle joué par le temps en Q18 est ici joué par la position.

### Q23
> [!INDICATION]
> Pour les sens, choisir d'abord un point de vue sur l'axe. Pour les nombres de spires, distinguer un champ intérieur de solénoïde et un champ au centre d'une bobine courte.

> [!INDICATION]
> Le profil mesuré est celui du champ total. À chaque estimation, identifier l'enroulement dominant ou soustraire le fond produit par l'autre.

#### Solution

Plaçons-nous du côté $+z$, le regard dirigé vers l'enroulement. Par la règle de la main droite, un courant **antihoraire** donne un champ axial dirigé vers l'observateur ($B_z>0$), un courant **horaire** un champ s'en éloignant ($B_z<0$). Ainsi, si l'on lit un lobe positif dominé par le solénoïde et un lobe négatif dominé par la bobine, on conclut à un courant antihoraire dans le premier et horaire dans la seconde. La diminution exigée en Q20 seule ne démontre pas ce changement de signe.

Pour obtenir les ordres de grandeur :

- **Solénoïde.** Loin des extrémités d'un enroulement long, le champ est de l'ordre de $\mu_0 I$ fois le nombre de spires par mètre. Si $L_s$ est la longueur utile et $B_s$ le champ intérieur représentatif, on prend $N_s\sim L_s|B_s|/(\mu_0 I)$. Si le bobinage varie lentement, utiliser le champ moyen sur la longueur plutôt qu'une valeur de crête.
- **Bobine.** Une spire circulaire de rayon $R_b$ donne au centre un champ de module $\mu_0 I/(2R_b)$. Pour des spires proches de même rayon moyen, $N_b\sim2R_b|B_b|/(\mu_0 I)$, où $B_b$ est le champ attribuable à la bobine seule au centre.

Avec $I=3{,}4\ \mathrm A$, le dénominateur $\mu_0 I$ vaut $4{,}3\times10^{-6}\ \mathrm{T\,m}$. Il resterait à convertir les lectures en teslas et les longueurs en mètres. **La courbe signée et les dimensions ne sont pas disponibles dans le texte fourni** ; des nombres de spires ne se déduisent pas du seul courant ni de la variation idéale de $275\ \mathrm G$.

### Q24
> [!INDICATION]
> Examiner où le profil idéal change le plus rapidement et quelle est la portée spatiale du champ d'une bobine courte.

#### Solution

La pente de la racine carrée de Q22 devient très forte près de la sortie. Le champ d'un solénoïde long, en particulier son champ de fuite à l'extrémité, ne reproduit pas naturellement cette partie du profil. **Ajouter une bobine courte permet une correction concentrée sur cette région.**

On peut par exemple soustraire du champ en sortie, voire produire un champ de signe opposé, tout en préservant l'essentiel du champ en amont. Cela donne une liberté de conception supplémentaire pour fixer la vitesse de sortie et limiter le champ indésirable près du piège. Il n'est pas nécessaire de supposer que les deux courants sont réglés indépendamment : la géométrie et le nombre de spires permettent déjà d'agir sur la forme du profil.

### III.B — Le piège magnéto-optique

**III.B.1) Force exercée par les lasers en l'absence du champ magnétique**

### Q25
> [!INDICATION]
> Pour chaque faisceau, faire intervenir son sens une première fois dans le décalage Doppler et une seconde fois dans la projection de la force.

#### Solution

Un atome allant vers $+x$ fuit le faisceau qui se propage vers $+x$ et rencontre celui qui se propage vers $-x$. Il reçoit donc respectivement les pulsations $(1-v_x/c)\omega_L$ et $(1+v_x/c)\omega_L$. Après soustraction de $\omega_0$ et division par $\Gamma/2$, cela donne $\delta_\pm=\Delta\mp V$.

La force de chaque laser est dirigée dans son sens de propagation. Sur un même axe orienté vers $+x$, les deux expressions sont donc

$$\boxed{F_+=\frac{F_{\max}}{1+(\Delta-V)^2}}$$

$$\boxed{F_-=-\frac{F_{\max}}{1+(\Delta+V)^2}}$$

> [!PIEGE]
> Le carré du désaccord ne rend pas les deux forces positives. Il règle leur norme ; leur direction est celle du transfert d'impulsion.

### Q26
> [!INDICATION]
> Tracer d'abord chaque pic de résonance en repérant sa position et son signe. Pour conclure sur le freinage, examiner le signe de la puissance $F_xv_x$.

#### Solution

En additionnant les projections, les termes indépendants de $V$ et ceux en $V^2$ s'annulent **au numérateur** :

$$\frac{F_x}{F_{\max}}=\frac{4\Delta V}{[1+(\Delta-V)^2][1+(\Delta+V)^2]}$$

Pour $\Delta=+1$, le pic positif est centré en $V=1$ et le pic négatif en $V=-1$. La somme est la courbe impaire $4V/(V^4+4)$. Pour un tracé sur les mêmes axes, prendre les points ci-dessous et prolonger les courbes par leurs ailes tendant vers zéro :

| $V$ | $-2$ | $-1$ | $0$ | $1$ | $2$ |
|---|---:|---:|---:|---:|---:|
| $F_+/F_{\max}$ | $1/10$ | $1/5$ | $1/2$ | $1$ | $1/2$ |
| $F_-/F_{\max}$ | $-1/2$ | $-1$ | $-1/2$ | $-1/5$ | $-1/10$ |
| $F_x/F_{\max}$ | $-2/5$ | $-4/5$ | $0$ | $4/5$ | $2/5$ |

Pour $V>0$, la force totale est positive dans ce tracé : il n'y a pas freinage mais accélération. Le dénominateur de l'expression générale étant positif, on doit inverser le signe de $\Delta$ pour que $F_xv_x<0$. **Il faut désaccorder le laser vers le rouge : $\omega_L<\omega_0$.** Le faisceau rencontré de face est alors rapproché de la résonance par effet Doppler et s'oppose plus fortement au mouvement.

### Q27
> [!INDICATION]
> Dans la somme sous forme d'un quotient, le numérateur est déjà du premier ordre. Quel ordre suffit-il de garder au dénominateur ?

#### Solution

Au voisinage de $V=0$, la valeur constante du dénominateur est $(1+\Delta^2)^2$. La force est impaire en $V$ ; le premier terme négligé dans son développement est cubique. Au premier ordre,

$$F_x\simeq\frac{4\Delta F_{\max}}{(1+\Delta^2)^2}V$$

L'identification avec $-\alpha V$ donne

$$\boxed{\alpha=-\frac{4\Delta F_{\max}}{(1+\Delta^2)^2}}$$

Ce coefficient est positif dans le cas refroidissant. Comme $V$ est adimensionné, $\alpha$ s'exprime ici en newtons. Pour obtenir un coefficient multipliant la vitesse **en $\mathrm{m\,s^{-1}}$**, comme en Q7, il faudrait encore multiplier par $2\omega_L/(\Gamma c)$.

**III.B.2) Force exercée par les lasers en présence du champ magnétique**

### Q28
> [!INDICATION]
> Sur l'axe, sommer deux champs de même profil, décalés de part et d'autre de $O$. Distinguer la parité du champ et le signe de sa pente.

#### Solution

La symétrie de révolution interdit une composante transverse sur l'axe commun. Modélisons les deux bobines par des enroulements circulaires identiques, centrés en $-d$ et $+d$. Pour une seule bobine de rayon $R$ et de $N_c$ spires, la valeur absolue du champ axial à l'abscisse relative $u$ est

$$f(u)=\frac{\mu_0N_c i R^2}{2(R^2+u^2)^{3/2}}$$

Ce profil est pair et $f'(d)<0$ pour $d>0$. Les courants sont opposés. Le sens retenu dans l'énoncé pour $i>0$ correspond au champ élémentaire vers $+x$ à gauche et vers $-x$ à droite. Le champ total est donc $B_x(x)=f(x+d)-f(x-d)$. Il s'annule au centre. Un petit déplacement vers la droite renforce en valeur absolue la contribution négative et affaiblit la contribution positive.

Plus précisément, $B_x'(0)=2f'(d)$. En posant $B'=-2f'(d)>0$, il vient

$$\boxed{\vec B(x,0,0)=-B'x\,\vec e_x+O(x^3)}$$

Le reste commence à l'ordre trois par imparité. L'opposition des courants explique le zéro central ; inverser les deux courants conserverait ce zéro mais inverserait la pente.

### Q29
> [!INDICATION]
> Factoriser le signe du faisceau dans les deux décalages, Doppler et Zeeman. Tester ensuite le sens de la force à vitesse nulle, pour $x>0$.

#### Solution

Dans $\delta_i$, on soustrait à la fois le terme Doppler $\omega_L\vec v\cdot\vec e_i/c$ et le déplacement de transition $m\mu_B\vec B\cdot\vec e_i/\hbar$. Tous deux changent de signe quand on échange les faisceaux. Les expressions de Q25 restent donc valables en écrivant $\delta_\pm=\Delta\mp V_{\mathrm{eff}}$, avec

$$V_{\mathrm{eff}}=V+\frac{2m\mu_B}{\hbar\Gamma}B_x$$

En introduisant le gradient de Q28, la force linéarisée devient

$$F_x\simeq-\alpha V+\alpha\frac{2m\mu_B B'}{\hbar\Gamma}x$$

Pour le désaccord rouge, le premier terme est un frottement. À $x>0$ et $V=0$, le second doit être négatif pour ramener l'atome vers le centre. D'où **$m<0$** avec la convention de champ utilisée ici.

> [!METHODE]
> Pour distinguer frottement et rappel, faire deux tests séparés : atome en mouvement au centre, puis atome immobile hors du centre.

### Q30
> [!INDICATION]
> Reprendre la définition utilisée dans le four en convertissant le millikelvin avant de calculer la longueur thermique.

#### Solution

$0{,}1\ \mathrm{mK}$ correspond à $10^{-4}\ \mathrm K$. Avec $T\Lambda_T^2=h^2/(2\pi Mk_B)$, on trouve $\Lambda_{T_P}\simeq1{,}87\times10^{-8}\ \mathrm m$. Pour la densité **au centre**, le résultat est

$$\boxed{\mathcal D_P=n_P^\star\Lambda_{T_P}^3\simeq1{,}3\times10^{-7}}$$

La progression depuis le four est de près de sept ordres de grandeur en densité de phase. Pourtant, le seuil de condensation est encore très éloigné : le piégeage magnéto-optique n'est pas l'étape finale.

## Partie IV — Le refroidissement évaporatif et la condensation de Bose-Einstein

Dans le piège purement magnétique, il faut d'abord produire un minimum de la **norme** du champ, puis sélectionner les atomes pour lesquels ce minimum est un puits de potentiel. On étudie ensuite la variation de température d'une population qui n'est plus constante.

### IV.A — Le piège magnétique

**IV.A.1) Champ quadrupolaire créé par les quatre fils**

### Q31
> [!INDICATION]
> Choisir des coordonnées cylindriques autour du fil, non autour du centre du piège. Utiliser les symétries avant de choisir un contour d'Ampère.

#### Solution

Le champ est indépendant de $z$ par translation et sa norme ne dépend pas de l'angle autour du fil par rotation. Tout plan contenant le fil est un plan de symétrie des courants ; le champ magnétique, axial au sens des symétries, y est perpendiculaire. Le champ est donc orthoradial. Sur un cercle de rayon $\rho_1$ centré sur l'axe du fil, le théorème d'Ampère donne

$$2\pi\rho_1 B_{\varphi_1}=\mu_0 I$$

Ainsi, en tout point hors du fil,

$$\boxed{\vec B_1=\frac{\mu_0 I}{2\pi\rho_1}\vec e_{\varphi_1}}$$

En version vectorielle, si $\vec\rho_1$ va du point le plus proche sur le fil vers le point d'observation, on peut remplacer $\vec e_{\varphi_1}$ par $\vec e_z\times\vec\rho_1/\rho_1$. Cette écriture conserve le sens de circulation lors du passage en cartésiennes.

### Q32
> [!INDICATION]
> Former d'abord le champ cartésien exact. Au premier ordre, développer aussi le dénominateur : la distance au fil varie avec le point d'observation.

#### Solution

Le premier fil passe par $x=-D$. Le vecteur allant de son axe au point d'observation est $\vec\rho_1=(D+x)\vec e_x+y\vec e_y$. Le produit vectoriel de Q31 donne

$$\vec B_1=\frac{\mu_0 I}{2\pi}\frac{-y\vec e_x+(D+x)\vec e_y}{(D+x)^2+y^2}$$

On factorise les puissances de $D$. Le préfacteur devient $\mu_0I/(2\pi D)=B_1/4$ et le dénominateur réduit est $(1+x')^2+y'^2$. Son inverse vaut $1-2x'$ au premier ordre. Le produit du numérateur par cet inverse donne

$$\boxed{\vec B_1\simeq\frac{B_1}{4}\left[-y'\vec e_x+(1-x')\vec e_y\right]}$$

Contrôle : pour $y=0$ et $x>0$ petit, le point s'éloigne du fil. Le champ est bien suivant $+y$ et diminue.

### Q33
> [!INDICATION]
> Au centre, les champs des deux fils se compensent. Vérifier séparément si leurs gradients se compensent aussi.

#### Solution

Pour le fil en $x=D$, le numérateur réduit est $-y'\vec e_x+(x'-1)\vec e_y$. L'inverse du dénominateur $(1-x')^2+y'^2$ vaut maintenant $1+2x'$ au premier ordre. D'où

$$\vec B_2\simeq\frac{B_1}{4}\left[-y'\vec e_x-(1+x')\vec e_y\right]$$

Le terme constant suivant $\vec e_y$ est l'opposé de celui du premier fil ; les termes linéaires sont les mêmes. On obtient

$$\boxed{\vec B_1+\vec B_2\simeq-\frac{B_1}{2}(y'\vec e_x+x'\vec e_y)}$$

Un zéro du champ n'est donc pas un zéro de son gradient.

### Q34
> [!INDICATION]
> Observer le champ de Q33 sur les deux diagonales du plan. Que devient chacune sous la rotation reliant les deux paires de fils ?

> [!INDICATION]
> Une rotation de la géométrie et une inversion des courants sont deux opérations distinctes sur le champ.

#### Solution

Sur $y=x$, le champ de la première paire est dirigé vers l'origine. Sur $y=-x$, il est dirigé vers l'extérieur, avec la même proportionnalité à la distance. Ces deux directions indépendantes caractérisent le champ linéaire. Un quart de tour échange la diagonale entrante et la diagonale sortante : le champ ainsi tourné est l'opposé du premier, au même point d'observation.

Or les deux fils sur $Oy$ ont aussi des courants **de sens opposé à ceux de la paire sur $Ox$**, comme le requiert la configuration alternée de Ioffé. Cette inversion change une seconde fois le signe du champ. La seconde paire reproduit donc le champ de la première, sans terme constant. Le total est

$$\boxed{\vec B_{\mathrm{fils}}\simeq-B_1(y'\vec e_x+x'\vec e_y)}$$

Cette conclusion vaut au premier ordre autour de $O$, pas en tout point du plan près de chacun des quatre fils.

**IV.A.2) Interaction dipôle-champ**

### Q35
> [!INDICATION]
> Chercher une énergie qui soit minimale lorsque le moment magnétique s'aligne dans le sens du champ.

#### Solution

Pour un dipôle magnétique permanent dans un champ extérieur, l'énergie d'interaction est, à une constante près,

$$\boxed{\mathcal E=-\vec{\mathcal M}\cdot\vec B}$$

Elle dépend à la fois de la valeur du champ au point considéré et de l'orientation du dipôle.

### Q36
> [!INDICATION]
> Faire successivement deux études de stabilité : d'abord en angle à position fixée, ensuite en position avec l'orientation stable imposée.

#### Solution

À position fixée, $\mathcal E(\theta)=-\mathcal M B\cos\theta$. Les orientations parallèle et antiparallèle ont toutes deux un couple nul, mais seule l'orientation parallèle de même sens correspond au minimum d'énergie. Le potentiel de translation, si le dipôle suit cette orientation, devient alors $\mathcal E_{\mathrm{st}}(\vec r)=-\mathcal M B(\vec r)$.

Dans l'expression fournie de $B$, la correction en $z^2$ est positive et celle en $x^2+y^2$ aussi, d'après l'inégalité du sujet. S'éloigner de $O$ augmente $B$ et **diminue** l'énergie de ce dipôle. Par conséquent, **le centre est un équilibre instable pour la translation ; ce n'est pas un piège classique pour un dipôle aligné.**

### Q37
> [!INDICATION]
> Pour un sous-niveau donné, l'énergie est un coefficient constant multiplié par $B$. Quel doit être le signe de ce coefficient ?

> [!INDICATION]
> Identifier chaque terme quadratique à celui d'un oscillateur de masse égale à la masse atomique.

#### Solution

Cette fois le dipôle n'est pas libre de rejoindre à chaque instant l'état de plus basse énergie d'orientation. On suppose $m_F$ conservé. Il faut choisir $g_Fm_F<0$ pour que $\mu_{\mathrm{eff}}=-m_Fg_F\mu_B$ soit positif. L'énergie d'interaction $\mu_{\mathrm{eff}}B$ augmente alors lorsqu'on quitte le minimum de champ.

Soustrayons la constante $\mu_{\mathrm{eff}}B_0$. Le coefficient de $z^2$ est $\mu_{\mathrm{eff}}B''/z_0^2$ et doit valoir $M\omega_z^2/2$. Celui de $x^2$ ou de $y^2$ doit valoir $M\omega_r^2/2$. On en déduit

$$\boxed{\omega_z=\sqrt{\frac{2\mu_{\mathrm{eff}}B''}{M z_0^2}}}$$

$$\boxed{\omega_r=\sqrt{\frac{\mu_{\mathrm{eff}}}{M}\left(\frac{B_1^2}{B_0D^2}-\frac{B''}{z_0^2}\right)}}$$

> [!PIEGE]
> $B''$ est le symbole du coefficient de $(z/z_0)^2$ dans l'énoncé. La dérivée seconde du champ axial par rapport à $z$ vaut $2B''/z_0^2$, non $B''$.

### IV.B — Le refroidissement évaporatif

### Q38
> [!INDICATION]
> Choisir le zéro d'énergie au fond du piège et compter l'énergie emportée par les seuls atomes sortants.

#### Solution

L'énergie initiale du nuage est $3N_0k_BT_0$. Après retour à l'équilibre, il reste une énergie $3N_1k_BT_1$ dans le piège. Les $N_0-N_1$ atomes évacués ont emporté en moyenne $\eta k_BT_0$ chacun. Dans le modèle énergétique de l'évaporation,

$$\boxed{3N_0T_0=3N_1T_1+\eta(N_0-N_1)T_0}$$

Par exemple, si $\eta=3$, les atomes éliminés emportent exactement l'énergie moyenne initiale et $T_1=T_0$. Il y a bien refroidissement pour $\eta>3$ dans le domaine où cette opération est réalisable.

### Q39
> [!INDICATION]
> Dans un intervalle infinitésimal, $\mathrm dN$ est la variation du nombre restant, pas le nombre positif de particules évacuées.

#### Solution

L'énergie $U=3Nk_BT$ varie à la fois parce que des atomes partent et parce que les atomes restants changent de température. Le nombre évacué est $-\mathrm dN$, avec $\mathrm dN<0$. La variation d'énergie **du gaz restant** est donc $\mathrm dU=\eta k_BT\,\mathrm dN$. En différentiant l'expression de $U$,

$$3N\,\mathrm dT+3T\,\mathrm dN=\eta T\,\mathrm dN$$

D'où

$$\boxed{\frac{\mathrm dT}{T}=\frac{\eta-3}{3}\frac{\mathrm dN}{N}}$$

Avec $\eta\simeq7$, la variation de température a le même signe que celle du nombre d'atomes : les deux diminuent.

### Q40
> [!INDICATION]
> Comparer l'énergie potentielle harmonique à $k_BT$ pour estimer l'extension du nuage suivant un axe.

#### Solution

Un déplacement $u_i$ suivant la direction $i$ coûte l'énergie potentielle $M\omega_i^2u_i^2/2$. À température plus basse, les positions éloignées du centre, coûteuses en énergie, sont moins peuplées. L'extension thermique dans cette direction est de l'ordre de

$$\ell_i\sim\sqrt{\frac{k_BT}{M\omega_i^2}}$$

Le produit des trois extensions varie donc comme $T^{3/2}$ à piège inchangé. Si $N$ ne change pas, les mêmes atomes occupent un volume caractéristique plus petit : **la densité centrale augmente**. C'est l'origine du facteur $T^{-3/2}$ dans la loi de densité donnée pour la suite.

### Q41
> [!INDICATION]
> Dans la densité de phase, repérer les deux facteurs qui augmentent quand la température baisse. Utiliser une différentielle logarithmique pour tenir compte des pertes.

#### Solution

Il y a deux effets distincts : le nuage se contracte dans le piège, et la longueur d'onde thermique de chaque atome augmente. Avec $n_0^\star\propto NT^{-3/2}$ et $\Lambda_T^3\propto T^{-3/2}$, on obtient $\mathcal D_0\propto NT^{-3}$. Ainsi,

$$\frac{\mathrm d\mathcal D_0}{\mathcal D_0}=\frac{\mathrm dN}{N}-3\frac{\mathrm dT}{T}$$

L'insertion du bilan de Q39 ramène le membre de droite à $(4-\eta)\mathrm dN/N$. Comme $\mathrm dN$ est négatif, **la densité de phase augmente pour $\eta>4$**. La valeur critique $4$ n'assure que sa constance.

> [!PIEGE]
> Les seuils de refroidissement et de gain de densité de phase ne coïncident pas. Pour $3<\eta<4$, le nuage refroidit, mais les pertes d'atomes l'emportent pour la densité de phase.

### Q42
> [!INDICATION]
> Intégrer entre l'état initial avant évaporation et l'état courant. Pour discuter une limite, préciser si l'on fixe la perte d'atomes ou la durée de l'évaporation.

#### Solution

À $\eta$ constant, Q41 donne une proportionnalité entre $\mathrm d\ln\mathcal D_0$ et $\mathrm d\ln N$. L'intégration, avec $\mathcal D_P$ et $N_P$ comme valeurs de départ, donne

$$\boxed{\mathcal D_0(t)=\mathcal D_P\left(\frac{N(t)}{N_P}\right)^{4-\eta}}$$

Pour $\eta=7$, par exemple, le gain est le cube de l'inverse de la fraction restante. Pour $\eta\to\infty$, deux lectures de la même loi sont utiles :

- À fraction restante $0<N/N_P<1$ fixée, le gain théorique tend vers l'infini.
- À gain fixé $G=\mathcal D_0/\mathcal D_P>1$, la fraction restante vaut $G^{-1/(\eta-4)}$ et tend vers un. L'évaporation devient, dans ce sens, très économe en atomes.

Cela ne signifie pas un refroidissement arbitrairement rapide. L'élimination ne concerne alors que la queue de très haute énergie, presque vide. **Le bilan donne un gain par perte d'atomes, pas un gain par seconde.** De plus, la loi classique du gaz thermique ne décrit pas un condensat de densité arbitrairement grande.

### Q43
> [!INDICATION]
> Réutiliser $T\Lambda_T^2$ de Q4. Comparer le résultat numérique au seuil exact et pas seulement à l'unité.

#### Solution

Pour $T=2\times10^{-8}\ \mathrm K$, on obtient

$$\Lambda_T=\sqrt{\frac{h^2}{2\pi M k_BT}}\simeq1{,}32\ \mathrm{\mu m}$$

Le cube de cette longueur vaut environ $2{,}31\times10^{-18}\ \mathrm{m^3}$. Avec $n_0^\star=5\times10^{17}\ \mathrm{m^{-3}}$,

$$\boxed{\mathcal D_0\simeq1{,}2}$$

Le gaz approche le régime dégénéré. Avec les nombres fournis, il ne faut cependant pas annoncer le franchissement du seuil $2{,}612$.

### IV.C — Preuve expérimentale de la Condensation de Bose-Einstein

### Q44
> [!INDICATION]
> Écrire la position d'un atome à l'issue d'un vol sans force. Quand la dispersion des positions initiales peut-elle être négligée ?

> [!INDICATION]
> L'image d'absorption est une projection. Choisir un axe dans son plan, mesurer la dispersion du nuage sur cet axe et utiliser l'équipartition pour cette seule composante.

#### Solution

Soit $u$ une coordonnée dans le plan de la caméra. Le mouvement libre donne $u(\tau)=u(0)+v_u(0)\tau$. Si $\tau\sigma_{v_u}\gg\sigma_{u,0}$, la largeur finale provient essentiellement des différences de vitesse entre atomes et non de leurs différentes positions de départ. À un changement d'échelle par $\tau$ près, la répartition des positions finales restitue donc celle des vitesses initiales. L'intégration de la densité le long du faisceau d'imagerie ne conserve que la **distribution projetée**.

La première image, à $39{,}516\ \mathrm{MHz}$, correspond à un gaz thermique. On a $\sigma_{v_u}^2=k_BT/M$. La largeur en écart-type de la densité projetée, notée $\sigma_{\mathrm{im}}$, vérifie à long temps de vol

$$\boxed{T\simeq\frac{M\sigma_{\mathrm{im}}^2}{k_B\tau^2}}$$

Pour exploiter la figure originale, il faudrait mesurer la largeur du nuage et la rapporter à la largeur du cadre. On peut par exemple utiliser le profil de densité obtenu par l'absorption ; pour une gaussienne de largeur totale à mi-hauteur $w$, l'écart-type vaut $w/(2\sqrt{2\ln 2})$. Une fois la fraction $f=\sigma_{\mathrm{im}}/(0{,}75\ \mathrm{mm})$ mesurée, la conversion numérique à $22\ \mathrm{ms}$ est

$$T\simeq1{,}2\times10^{-5}f^2\ \mathrm K$$

**La largeur du cadre est indiquée, mais la tache du premier nuage n'est pas visible dans l'extraction.** Prendre $f=1$ reviendrait à confondre une dimension de l'image et un écart-type de la distribution ; la température numérique ne peut donc pas être attribuée au nuage sur cette seule base.

### Q45
> [!INDICATION]
> Comparer ce qu'une image mesure à temps court et à temps long. Relier les dispersions correspondantes dans le cas où l'inégalité de Heisenberg est saturée.

> [!INDICATION]
> Pour justifier la forme initiale du condensat, minimiser l'énergie de l'oscillateur dans chaque direction. Pour le nuage thermique, remplacer ce raisonnement par l'équipartition.

#### Solution

L'inégalité de Heisenberg spatiale porte sur une coordonnée $u$ et la composante d'impulsion conjuguée $p_u$ :

$$\boxed{\sigma_u\sigma_{p_u}\geq\frac{\hbar}{2}}$$

Les deux facteurs sont les écarts-types des mesures dans le même état quantique, et non des incertitudes instrumentales. Dans le modèle harmonique du sujet, le condensat satisfait l'égalité dans chaque direction.

**Condensat.** Considérons une direction propre $i$ de pulsation $\omega_i$. Dans l'état fondamental centré et sans mouvement moyen, si la largeur initiale est $\sigma$, l'énergie moyenne dans cette direction vaut

$$E_i(\sigma)=\frac{\hbar^2}{8M\sigma^2}+\frac{M\omega_i^2\sigma^2}{2}$$

Le premier terme vient de la dispersion d'impulsion imposée par l'égalité de Heisenberg. Le minimum du total donne $\sigma_{i,0}^2=\hbar/(2M\omega_i)$, puis $\sigma_{v_i}^2=\hbar\omega_i/(2M)$. **Un confinement plus serré produit donc une dispersion de vitesse plus grande.**

Initialement la covariance symétrisée position-vitesse est nulle : dans le piège stationnaire, la variance de position ne change pas, et sa dérivée est le double de cette covariance. Après libération, la variance de $u_i(0)+\tau v_i(0)$ est alors

$$\sigma_i^2(\tau)=\frac{\hbar}{2M\omega_i}(1+\omega_i^2\tau^2)$$

Dans un plan d'image contenant $z$ et une direction transverse $r$, le rapport $\sigma_r/\sigma_z$ part de $\sqrt{\omega_z/\omega_r}<1$ et tend vers $\sqrt{\omega_r/\omega_z}>1$. Il passe par un à $\tau=1/\sqrt{\omega_r\omega_z}$. L'axe initialement court devient donc le grand axe à temps long : c'est **l'inversion d'ellipticité**.

**Nuage thermique.** Pour un gaz classique dans le même piège, les termes de position et de vitesse de l'énergie se séparent. Il n'y a pas de covariance position-vitesse et l'équipartition donne

$$\begin{aligned}
\sigma_{i,0}^2&=\frac{k_BT}{M\omega_i^2},\\
\sigma_{v_i}^2&=\frac{k_BT}{M}.
\end{aligned}$$

L'anisotropie initiale est donc uniquement celle des **positions**. Les vitesses ont la même dispersion dans chaque direction. Pendant le vol balistique,

$$\sigma_{i,\mathrm{th}}^2(\tau)=\frac{k_BT}{M}\left(\omega_i^{-2}+\tau^2\right)$$

Le même terme positif s'ajoute aux deux variances de position. Leur différence garde son signe et leur rapport tend vers un. **Le nuage thermique peut devenir presque circulaire, mais le petit axe ne dépasse pas le grand.**

## Bilan

- **Choisir la bonne grandeur de comparaison.** Pour le gaz, c'est $\Lambda_T/d$ ; pour la mélasse, le rapport temps de traversée/temps d'amortissement ; pour l'imagerie, le rapport déplacement de vol/taille initiale.
- **Écrire la résonance dans un seul référentiel.** Comparer la pulsation reçue par l'atome et la pulsation de sa transition. Cette précaution fixe aussi bien le sens du balayage du laser que celui de la variation du champ Zeeman.
- **Ne pas confondre arrêt et confinement.** Une force opposée à la vitesse amortit le mouvement ; pour concentrer les atomes autour d'un point, il faut en plus un rappel, ou un minimum d'énergie potentielle.
- **Faire le bilan du système ouvert.** Pour l'évaporation, l'énergie emportée par atome perdu décide du refroidissement ; les pertes de population décident, avec lui, du gain de densité de phase.
- **Interpréter une largeur avant de la mesurer.** En vol court, elle sonde principalement la position ; en vol long, principalement la vitesse. C'est la comparaison selon deux axes qui distingue ici l'expansion du condensat de celle du gaz thermique.
