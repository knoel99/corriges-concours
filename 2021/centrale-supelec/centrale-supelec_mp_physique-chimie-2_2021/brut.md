# Centrale-Supélec MP — Physique-chimie 2 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | Claude Sonnet 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/34677353e1c47050ddcc4e775bec5363a2b40c84#diff-ec06dae7cc058adce2b4ad0f43d726064c30eca14bc42b0778e8bc7a979211a8) |

## Présentation du sujet

L'épreuve dure 4 heures, calculatrice autorisée. Les 41 questions portent sur trois objets : le dioxyde de plutonium du combustible MOX (Q1–Q6), les résines employées pour purifier l'eau du circuit primaire (Q7–Q17) et le spectromètre ICP-AES utilisé pour analyser cette eau (Q18–Q41). La dernière partie distingue la résolution du réseau optique et le mécanisme de chauffage de la torche à plasma.

## Partie I — Le plutonium dans le combustible nucléaire MOX

**I.A — Présentation du plutonium**

### Q1
#### Solution

Le plus grand nombre quantique principal occupé est 7 ; la sous-couche en cours de remplissage est $5f$. Le plutonium appartient au **bloc $f$, à la période 7 et à la famille des actinides**. Les 86 électrons de la configuration $[\mathrm{Rn}]$ sont les électrons de cœur. Les **huit électrons de valence** sont ceux de $5f^6$ et $7s^2$.

### Q2
#### Solution

La sous-couche $5f$ comporte sept orbitales. D'après la règle de Hund, ses six électrons occupent six orbitales distinctes avec des spins parallèles. Les deux électrons $7s$ sont appariés : il y a **six électrons célibataires**. Un quadruplet possible, dans l'ordre nombre quantique principal, nombre quantique orbital, nombre quantique magnétique orbital et nombre quantique magnétique de spin, est

$$\boxed{(n,l,m_l,m_s)=(5,3,-3,+1/2)}$$

**I.B — Oxyde de plutonium**

### Q3
#### Solution

L'électroneutralité impose $4x-2y=0$, soit $y=2x$ : la formule minimale est $\mathrm{PuO_2}$. Pour chaque espèce, le nombre d'ions en propre est la somme des contributions des sommets (poids $1/8$), des arêtes ($1/4$), des faces ($1/2$) et de l'intérieur ($1$).

**Structure A** (type **fluorine**) :

- ions des sommets et des centres des faces : $8/8+6/2=4$ ;
- ions des huit sites tétraédriques, tous intérieurs : $8$.

**Structure B** (type chlorure de sodium) :

- ions des sommets et des centres des faces : $8/8+6/2=4$ ;
- ions des milieux des arêtes et du centre : $12/4+1=4$.

La structure B contient autant d'ions de chaque sorte : elle correspond à un composé $1:1$, de formule « PuO », incompatible avec la neutralité pour $\mathrm{Pu}^{4+}$ et $\mathrm{O}^{2-}$. Seule la **structure A** convient, avec deux fois plus d'ions dans les sites tétraédriques que dans le réseau cubique à faces centrées. Les quatre ions du réseau cubique à faces centrées sont $\mathrm{Pu}^{4+}$, les huit ions des sites tétraédriques sont $\mathrm{O}^{2-}$ : l'oxyde est **$\mathrm{PuO_2}$** et la maille contient **quatre motifs $\mathrm{PuO_2}$**.

### Q4
#### Solution

Dans la structure fluorine, chaque oxyde a quatre cations aux sommets d'un tétraèdre ; chaque cation a huit oxydes aux sommets d'un cube. Les **coordinences de $\mathrm{Pu}^{4+}$ et $\mathrm{O}^{2-}$ sont respectivement 8 et 4**.

### Q5
#### Solution

Notons $d$ l'arête de la maille cubique. Avec quatre motifs de masse molaire $M=276\ \mathrm{g\,mol^{-1}}$, la masse volumique donne

$$d=\left(\frac{4M}{\rho\mathcal N_A}\right)^{1/3}\simeq 542\ \mathrm{pm}.$$

Le site tétraédrique de coordonnées réduites $(1/4,1/4,1/4)$ est à la distance $\sqrt{3}\,d/4$ du cation à l'origine. Par tangence,

$$\boxed{R_{\mathrm{Pu}}=\frac{\sqrt{3}}{4}d-R_{\mathrm O}\simeq 95\ \mathrm{pm}}$$

Le résultat dépasse la valeur tabulée de $86\ \mathrm{pm}$ d'environ $9\ \mathrm{pm}$, soit $10\,\%$. Un rayon ionique est un rayon effectif ; le modèle de sphères tangentes est approché.

### Q6
#### Solution

La somme des volumes des sphères ioniques, rapportée au volume de la maille, donne

$$\boxed{\mathcal C=\frac{4\pi}{3d^3}\left(4R_{\mathrm{Pu}}^3+8R_{\mathrm O}^3\right)\simeq 0{,}67}$$

Cela représente formellement deux tiers du volume. Le modèle n'est pas un empilement exact de sphères dures : la plus courte distance O–O, $d/2\simeq271\ \mathrm{pm}$, est légèrement inférieure à $2R_{\mathrm O}=280\ \mathrm{pm}$.

## Partie II — Les résines échangeuses d'ions et la purification de l'eau

**II.A — Synthèse des REI**

### Q7
#### Solution

L'identité $\Delta_r G^\circ=-RT\ln K^\circ$ donne, avec les grandeurs standard supposées constantes,

$$\log_{10}K^\circ=-\frac{\Delta_r H^\circ}{R\ln 10}\frac1T+\frac{\Delta_r S^\circ}{R\ln 10}.$$

Les points de la figure 4 sont alignés : $\log_{10}K^\circ$ est une fonction affine de $1/T$, de pente $s$ et d'ordonnée à l'origine $b$. L'identification donne

$$\Delta_r H^\circ=-R\ln(10)\,s$$

$$\Delta_r S^\circ=R\ln(10)\,b$$

Deux points lus sur le tracé, $(1/T,K^\circ)=(1{,}00\times10^{-3}\ \mathrm{K^{-1}},\,0{,}6)$ et $(2{,}50\times10^{-3}\ \mathrm{K^{-1}},\,4\times10^{-10})$, fournissent

$$s=\frac{\log_{10}(4\times10^{-10})-\log_{10}(0{,}6)}{(2{,}50-1{,}00)\times10^{-3}\ \mathrm{K^{-1}}}\simeq-6{,}1\times10^{3}\ \mathrm K$$

$$b=\log_{10}(0{,}6)-s\times1{,}00\times10^{-3}\ \mathrm{K^{-1}}\simeq5{,}9$$

D'où, avec $R\ln 10\simeq19{,}1\ \mathrm{J\,K^{-1}\,mol^{-1}}$ :

$$\boxed{\Delta_r H^\circ\simeq+1{,}2\times10^{2}\ \mathrm{kJ\,mol^{-1}}}$$

$$\boxed{\Delta_r S^\circ\simeq+1{,}1\times10^{2}\ \mathrm{J\,K^{-1}\,mol^{-1}}}$$

Ces valeurs viennent d'une lecture graphique : compter au mieux $\pm3\ \mathrm{kJ\,mol^{-1}}$ sur $\Delta_r H^\circ$ et $\pm5\ \mathrm{J\,K^{-1}\,mol^{-1}}$ sur $\Delta_r S^\circ$. $K^\circ$ croît avec $T$ (pente négative en $1/T$) et $\Delta_r H^\circ>0$ : la réaction est **endothermique**. Le signe de $\Delta_r S^\circ$ se prévoit sans calcul : la réaction fait passer d'une à deux moles de gaz, le désordre augmente et $\Delta_r S^\circ>0$ ; l'ordonnée à l'origine positive le confirme.

### Q8
#### Solution

Pour des gaz parfaits, avec $y_i$ les fractions molaires,

$$Q_r=\frac{y_S y_{\mathrm{H_2}}}{y_E}\frac{P}{P^\circ}.$$

À partir de l'équilibre, augmenter $P$ à température et composition fixées donne $Q_r>K^\circ$. L'évolution se fait **vers l'éthylbenzène**, côté qui comporte le moins de moles gazeuses.

### Q9
#### Solution

La loi de Van 't Hoff donne

$$\frac{\mathrm d\ln K^\circ}{\mathrm dT}=\frac{\Delta_r H^\circ}{RT^2}>0.$$

À pression et composition fixées, $Q_r$ ne change pas. Après chauffage d'un mélange initialement à l'équilibre, $Q_r<K^\circ$ : évolution **vers le styrène et le dihydrogène**.

### Q10
#### Solution

La température élevée favorise à la fois l'équilibre endothermique et la vitesse de réaction. Une pression voisine de la pression atmosphérique évite la pénalisation d'une forte pression sans nécessiter de vide. Le catalyseur à base d'oxydes de fer accélère l'approche de l'équilibre **sans modifier $K^\circ$**.

La vapeur d'eau peut apporter de la chaleur et limiter le refroidissement dû à la réaction. Traitée comme un gaz inerte, son addition **à $T,V$ fixés**, à quantités de gaz réactifs inchangées, ne modifie pas leurs pressions partielles $p_i=n_iRT/V$ : il n'y a pas de déplacement d'équilibre par cette seule addition. En revanche, si l'on compare deux alimentations **à même pression totale**, la dilution par la vapeur abaisse les pressions partielles réactives et favorise la conversion de l'éthylbenzène.

**II.B — Détermination de la capacité d'échange d'une résine**

### Q11
#### Solution

Les deux contre-ions étant monovalents, l'échange de Vanselow est

$$\boxed{\mathrm{H}^{+}_{\text{rés}}+\mathrm{Na}^{+}_{\mathrm{aq}}\rightleftharpoons\mathrm{H}^{+}_{\mathrm{aq}}+\mathrm{Na}^{+}_{\text{rés}}}$$

L'ion hydrogène libéré en solution y est neutralisé par la soude ; l'ion fixé ne subit pas directement la neutralisation.

### Q12
#### Solution

La réaction support du dosage de la soude restante est

$$\boxed{\mathrm{H_3O}^{+}_{\mathrm{aq}}+\mathrm{HO}^{-}_{\mathrm{aq}}\longrightarrow 2\,\mathrm{H_2O}_{(\ell)}}$$

Une mole d'acide dose une mole d'hydroxyde.

### Q13
#### Solution

Prélever $50{,}0\ \mathrm{mL}$ de solution sans billes à la pipette jaugée avec propipette. Placer le prélèvement dans un bécher sous agitation magnétique ; verser l'acide chlorhydrique avec une burette graduée. Relever le pH en fonction du volume d'acide versé et repérer l'inflexion du saut.

Capteurs de la figure 6 :

- **capteur 1** : cellule de conductimétrie (deux lames de platine) ;
- **capteur 2** : électrode de référence au calomel saturé (ECS), de potentiel stable ;
- **capteur 3** : électrode de verre, dont le potentiel dépend du pH ;
- **capteur 4** : électrode métallique fine, de type platine, pour les dosages redox.

On utilise ici un pH-mètre étalonné avec les **capteurs 3 et 2** : l'électrode de verre est l'électrode indicatrice, l'ECS fournit la référence de potentiel ; une électrode combinée réunirait les deux. Les capteurs 1 et 4 ne servent pas à un suivi pH-métrique.

### Q14
#### Solution

À l'équivalence, le prélèvement contient initialement $C_1V_{\mathrm{eq}}$ moles d'hydroxyde. La solution étant homogène, dans le volume total :

$$\boxed{n_{\mathrm{HO^-}}^r=\frac{V}{V_0}\,C_1V_{\mathrm{eq}}}$$

Avec $V_{\mathrm{eq}}=6{,}7\ \mathrm{mL}$, la valeur de calcul est **$1{,}34\times10^{-3}\ \mathrm{mol}$**.

### Q15
#### Solution

Pour une mesure unique, on effectue une **évaluation de type B**, à partir des caractéristiques de la verrerie, de la résolution et des conditions de lecture. Une dispersion de répétabilité ne peut pas être estimée sur ce seul essai. Une erreur de positionnement du ménisque à l'un des deux traits est possible. Si la tolérance de $\pm0{,}1\ \mathrm{mL}$ sur le volume délivré est modélisée par une loi uniforme, sa contribution à l'incertitude-type est $0{,}1/\sqrt{3}\ \mathrm{mL}$.

### Q16
#### Solution

Avec le facteur d'élargissement usuel $k\simeq2$ pour une couverture d'environ $95\,\%$, l'incertitude élargie est $U=2\times10^{-5}\ \mathrm{mol}$. Le résultat s'écrit

$$\boxed{n_{\mathrm{HO^-}}^r=(1{,}34\pm0{,}02)\times10^{-3}\ \mathrm{mol}\quad(k=2)}$$

### Q17
#### Solution

Chaque ion $\mathrm H^+$ échangé consomme en solution un hydroxyde. L'échange étant supposé complet sous soude en excès, la quantité échangeable est $CV-n_{\mathrm{HO^-}}^r$, soit $1{,}16\times10^{-3}\ \mathrm{mol}$. Pour la résine **humide**,

$$\boxed{\mathrm{CE}=\frac{CV-C_1V_{\mathrm{eq}}V/V_0}{m}\simeq 2{,}3\ \mathrm{mmol\,g^{-1}}}$$

## Partie III — La spectrométrie ICP-AES

**III.A — Spectroscopie et résolution**

**III.A.1) Interférences à deux ondes**

### Q18
#### Solution

L'incidence normale met les deux trous en phase. Soit $\vec u$ la direction commune des rayons qui convergent en $M$ après la lentille. La différence de marche, choisie dans le sens trajet depuis $S_2$ moins trajet depuis $S_1$, est la projection $\overrightarrow{S_2S_1}\cdot\vec u$. Les trous sont séparés selon $x$ et, en approximation paraxiale, $u_x\simeq x/f'$. Donc

$$\boxed{\delta(M)\simeq \frac{ax}{f'}}$$

### Q19
#### Solution

Soit $I_h(M)$ l'intensité donnée par un trou seul. Les deux ondes cohérentes de même amplitude ont un déphasage $2\pi\delta/\lambda$. Leur superposition donne

$$\boxed{I(M)=4I_h(M)\cos^2\!\left(\frac{\pi ax}{\lambda f'}\right)}$$

Les franges sont **rectilignes, parallèles à $Oy$ et équidistantes**. Le centre est brillant ; les maxima du facteur d'interférence sont aux abscisses $x=k\lambda f'/a$ pour $k$ entier. La diffraction par un trou de taille finie module leur intensité.

### Q20
#### Solution

Deux maxima successifs sont distants de

$$\boxed{i=\frac{\lambda f'}{a}\simeq 9{,}99\times10^{-4}\ \mathrm m\simeq1{,}0\ \mathrm{mm}}$$

### Q21
#### Solution

Pour un écart spectral de $20\ \mathrm{pm}$, le déplacement relatif de l'interfrange est $\Delta\lambda/\lambda\simeq4{,}0\times10^{-5}$. À l'ordre 1, le déplacement du maximum est d'environ $40\ \mathrm{nm}$ sur l'écran, contre $i/2\simeq0{,}50\ \mathrm{mm}$ du maximum au premier minimum. Même en augmentant l'ordre, le décalage en fraction de frange reste inférieur à $(a/\lambda)(\Delta\lambda/\lambda)\simeq0{,}008$, car la différence de marche ne dépasse pas $a$. **Les deux systèmes de franges se recouvrent sans donner deux pics séparés.**

**III.A.2) Interférences à $N$ ondes**

### Q22
#### Solution

La différence de marche entre ouvertures voisines est $a\sin\theta$, par projection de leur écart sur la direction d'observation. Avec la convention de Q18,

$$\boxed{\varphi=\frac{2\pi a}{\lambda}\sin\theta}$$

### Q23
#### Solution

Si $\varphi=2p\pi$, toutes les amplitudes sont en phase et le module de leur somme est maximal. L'entier $p$ est **l'ordre d'interférence du réseau**. La relation $a\sin\theta_p=p\lambda$ exige $|p|\lambda\leq a$. En particulier,

$$\boxed{\theta_1=\arcsin(\lambda/a)}$$

### Q24
#### Solution

Le pas est $a=(1800\ \mathrm{mm^{-1}})^{-1}\simeq556\ \mathrm{nm}$. On obtient

$$\boxed{\theta_1\simeq64{,}0^\circ}$$

Cette direction est très éloignée de l'axe : la projection paraxiale par la lentille centrée sur $Oz$ de III.A.1 n'est plus adaptée. Il faut recueillir le faisceau dans la direction diffractée.

### Q25
#### Solution

La somme des amplitudes est proportionnelle à $\sum_{k=0}^{N-1}e^{ik\varphi}$. En prenant le module au carré de cette somme géométrique, on obtient le facteur d'intensité

$$F(\varphi)=\frac{\sin^2(N\varphi/2)}{\sin^2(\varphi/2)}.$$

Les deux zéros voisins d'un maximum principal sont en $2p\pi\pm2\pi/N$ ; la **demi-largeur jusqu'au premier zéro** vaut $\Delta\varphi=2\pi/N$. En linéarisant $\varphi(\theta)$ au voisinage de $\theta_1$,

$$\boxed{\Delta\theta\simeq\frac{\lambda}{Na\cos\theta_1}}$$

La largeur éclairée donne $N\simeq\ell/a=90\,000$, d'où **$\Delta\theta\simeq2{,}3\times10^{-5}\ \mathrm{rad}$**.

### Q26
#### Solution

À l'ordre 1, la différentiation de $a\sin\theta_1=\lambda$ donne $|\theta'_1-\theta_1|\simeq|\lambda'-\lambda|/(a\cos\theta_1)$. En comparant cet écart à la demi-largeur de Q25, la résolution idéale est

$$\boxed{|\lambda'-\lambda|_{\min}\simeq\frac{\lambda}{N}}$$

### Q27
#### Solution

$$\boxed{\Delta\lambda_{\min}\simeq\frac{499{,}3\ \mathrm{nm}}{90\,000}\simeq5{,}5\ \mathrm{pm}}$$

Le réseau idéal sépare un écart plus petit que les $20\ \mathrm{pm}$ du spectromètre. La largeur des fentes, les aberrations de l'optique, une illumination non uniforme du réseau et la taille finie des éléments du détecteur peuvent dégrader la résolution instrumentale.

**III.B — Interaction champs – plasma dans la torche**

### Q28
#### Solution

Soient $\partial V$ une surface fermée orientée vers l'extérieur et $S$ une surface fixe de bord $\mathcal C$ orienté conformément à sa normale. Les quatre lois intégrales dans l'approximation magnétique sont

$$\begin{aligned}
\oiint_{\partial V}\vec E\cdot\mathrm d\vec S&=\frac{Q_{\mathrm{int}}}{\varepsilon_0},\\
\oint_{\mathcal C}\vec E\cdot\mathrm d\vec l&=-\frac{\mathrm d}{\mathrm dt}\iint_S\vec B\cdot\mathrm d\vec S,\\
\oiint_{\partial V}\vec B\cdot\mathrm d\vec S&=0,\\
\oint_{\mathcal C}\vec B\cdot\mathrm d\vec l&=\mu_0\iint_S\vec j\cdot\mathrm d\vec S.
\end{aligned}$$

La dernière relation **ne comporte pas de courant de déplacement**.

**III.B.1) Champ magnétique produit par les lames**

### Q29
#### Solution

Le champ de la lame gauche seule est invariant par translation selon $y$ et $z$. Chaque plan parallèle à $xOy$ est un plan de symétrie des courants ; le champ magnétique, vecteur axial, lui est normal. Notons $x_G=-a-b/2$ l'abscisse médiane de la lame et $u=x-x_G$. La réflexion dans le plan médian change le signe de $B_z$ entre points symétriques ; ainsi $B_z(x_G,t)=0$.

L'équation d'Ampère donne $\partial_x B_z=-\mu_0 j_y$, soit une pente $\mu_0J(t)$ dans la lame et nulle ailleurs. Il n'y a pas de nappe de courant singulière : le champ est continu. On trouve **$\vec B_G=B_{G,z}\vec e_z$**, avec

$$B_{G,z}(x,t)=\mu_0J(t)
\begin{cases}
-b/2 & u<-b/2,\\
u & |u|\le b/2,\\
b/2 & u>b/2.
\end{cases}$$

### Q30
#### Solution

La lame droite donne le profil précédent, translaté au centre $a+b/2$ et changé de signe. Les champs se compensent à l'extérieur et s'ajoutent entre les lames :

$$\vec B_{\mathrm{lames}}(x,t)=\mu_0J(t)
\begin{cases}
b\,\vec e_z & |x|\le a,\\
(a+b-|x|)\,\vec e_z & a<|x|<a+b,\\
\vec 0 & |x|\ge a+b.
\end{cases}$$

Le profil de $B_z$ est un **trapèze** : pour $J>0$, il monte linéairement de $0$ à $\mu_0Jb$ entre $-a-b$ et $-a$, reste en plateau jusqu'à $a$, puis redescend linéairement à zéro en $a+b$. Il est nul au-delà et s'inverse pour $J<0$.

**III.B.2) Propriétés dans le plasma**

### Q31
#### Solution

La variation du champ magnétique créé par les courants induit un champ électrique par la loi de Faraday. Les champs dépendent seulement de $x$ et $t$. La réflexion dans un plan parallèle à $xOy$ laisse les sources invariantes et impose $E_z=0$ pour le vecteur polaire $\vec E$. La rotation de $\pi$ autour de $Oz$ échange les lames en transformant chaque courant en l'autre : $E_x$ et $E_y$ sont impairs en $x$. Enfin, la neutralité et la loi de Gauss imposent $\partial_x E_x=0$ ; constante en $x$ et impaire, cette composante est nulle. Ainsi

$$\boxed{\vec E(x,t)=E(x,t)\vec e_y,\qquad E(-x,t)=-E(x,t)}$$

### Q32
#### Solution

Les électrons mobiles répondent au champ électrique par un courant qui crée lui aussi du champ magnétique. Il faut donc considérer le **champ total**. La symétrie par rapport à tout plan parallèle à $xOy$ impose, pour le vecteur axial $\vec B$, une direction suivant $z$. La rotation de $\pi$ autour de $Oz$ conserve cette composante tout en changeant $x$ en $-x$. Ainsi

$$\boxed{\vec B(x,t)=B(x,t)\vec e_z,\qquad B(-x,t)=B(x,t)}$$

### Q33
#### Solution

La composante $z$ de Maxwell-Faraday et la composante $y$ de Maxwell-Ampère donnent respectivement

$$\boxed{\partial_x E=-\partial_t B}$$

$$\boxed{\partial_x B=-\mu_0 j}$$

**III.B.3) Modèle non collisionnel**

### Q34
#### Solution

En dérivant la première relation de Q33 par rapport à $x$, puis en utilisant la seconde, on obtient $\partial_x^2 E=\mu_0\partial_t j$. La loi électronique donnée conduit à

$$\boxed{\partial_x^2 E-\frac{E}{\lambda^2}=0}$$

$$\boxed{\lambda=\sqrt{\frac{m}{\mu_0ne^2}}}$$

En unités SI, $\mu_0$ s'exprime en $\mathrm{kg\,m\,C^{-2}}$ ; $\mu_0ne^2/m$ est donc en $\mathrm{m^{-2}}$. **$\lambda$ est une longueur**, comme l'exige l'équation.

### Q35
#### Solution

À chaque instant, la solution spatiale est une combinaison de $\cosh(x/\lambda)$ et de $\sinh(x/\lambda)$. L'imparité élimine le premier terme : **$E(x,t)=A(t)\sinh(x/\lambda)$**. Par Faraday, $\partial_t B=-(A(t)/\lambda)\cosh(x/\lambda)$. Après intégration en temps et exclusion du champ statique, $B$ est proportionnel à $\cosh(x/\lambda)$. La valeur au bord fixe la normalisation :

$$\boxed{B(x,t)=B_0(t)\frac{\cosh(x/\lambda)}{\cosh(a/\lambda)}}$$

### Q36
#### Solution

En utilisant $\partial_x E=-\partial_t B$ avec $E(0,t)=0$, puis $j=-\partial_x B/\mu_0$, il vient

$$\boxed{E(x,t)=-\lambda\frac{\mathrm d B_0}{\mathrm dt}\frac{\sinh(x/\lambda)}{\cosh(a/\lambda)}}$$

$$\boxed{j(x,t)=-\frac{B_0(t)}{\mu_0\lambda}\frac{\sinh(x/\lambda)}{\cosh(a/\lambda)}}$$

### Q37
#### Solution

La puissance volumique cédée aux électrons est $\vec j\cdot\vec E$. Ici,

$$P_{\mathrm{vol}}(x,t)=\frac{1}{2\mu_0}
\left(\frac{\sinh(x/\lambda)}{\cosh(a/\lambda)}\right)^2
\frac{\mathrm d B_0^2}{\mathrm dt}.$$

La dérivée d'une fonction périodique a une moyenne nulle sur une période. Ainsi **$\langle P_{\mathrm{vol}}\rangle=0$ en tout point**. Les électrons restituent en moyenne toute l'énergie reçue ; ce modèle ne fournit pas le chauffage nécessaire pour compenser les pertes du plasma.

**III.B.4) Modèle collisionnel**

### Q38
#### Solution

Avec $j=\sigma E$, la loi d'Ampère donne $E=-\partial_x B/(\mu_0\sigma)$. En reportant dans Faraday, on trouve l'équation de **diffusion magnétique** :

$$\boxed{\partial_t B=\frac{1}{\mu_0\sigma}\partial_x^2 B}$$

### Q39
#### Solution

Dans l'équation de Q38, $D\,\partial_x^2B$ et $\partial_tB$ ont la même dimension : le coefficient de diffusion $D=1/(\mu_0\sigma)$ est une surface par temps. Comme $\delta^2=2D/\omega$, **$\delta$ a la dimension d'une longueur**. C'est l'épaisseur de peau.

### Q40
#### Solution

Avec la convention $e^{i\omega t}$, l'équation de diffusion donne $f''=i\mu_0\sigma\omega f$. Posons $\kappa=(1+i)/\delta$ ; alors $\kappa^2=i\mu_0\sigma\omega$. La solution paire est proportionnelle à $\cosh(\kappa x)$. Avec $f(a)=f_0$, le champ complexe vaut

$$\boxed{\underline{\vec B}(x,t)=f_0\frac{\cosh(\kappa x)}{\cosh(\kappa a)}e^{i\omega t}\vec e_z}$$

### Q41
#### Solution

L'amplitude électrique est $g=-f'/(\mu_0\sigma)$. La loi d'Ohm donne la puissance moyenne

$$\langle P_{\mathrm{vol}}\rangle=\frac{\sigma}{2}|g(x)|^2.$$

Elle est paire, nulle au centre car $g$ est impaire, et positive de part et d'autre. Lorsque $\omega$ augmente, $\delta$ diminue comme $\omega^{-1/2}$ : les courants induits et le chauffage se concentrent près des bords (**effet de peau**). Pour $a\gg\delta$, l'amplitude décroît vers l'intérieur sur la longueur $\delta$ et son carré sur $\delta/2$.

La figure 11 le confirme. À $a/\delta=0{,}6$, le profil est presque plat et très faible, environ $0{,}2$ sur les bords : à basse fréquence, le champ électrique induit, proportionnel à $\omega$, reste petit. Pour $a/\delta=2{,}0$, $2{,}8$ puis $3{,}4$, la valeur sur les bords passe d'environ $2{,}6$ à $4{,}9$ puis $7{,}4$ (unité arbitraire), tandis que la puissance reste quasi nulle près du centre, pour $|x|/a\lesssim0{,}25$.

À la fréquence $\nu\simeq10\ \mathrm{MHz}$, en prenant $\omega=2\pi\nu$, on trouve

$$\delta=\sqrt{\frac{2}{\mu_0\sigma\,2\pi\nu}}\simeq 5\ \mathrm{mm}.$$

Ainsi $a/\delta\simeq2$ pour $a=1\ \mathrm{cm}$, soit la courbe $a/\delta=2{,}0$ de la figure 11. Le **chauffage périphérique** est compatible avec l'anneau lumineux mentionné en vue axiale. Contrairement au modèle non collisionnel, la dissipation par effet Joule permet un apport moyen d'énergie susceptible d'entretenir le plasma ; le modèle plan ne prédit pas quantitativement la photographie de la torche cylindrique.

## Bilan

L'échange mesuré correspond à environ **$2{,}3\ \mathrm{mmol}$ de contre-ions par gramme de résine humide**. Pour l'analyse optique, les nombreuses ouvertures du réseau ramènent l'écart spectral idéalement séparable à **$5{,}5\ \mathrm{pm}$** à l'ordre 1. Pour l'entretien de la source, la pénétration limitée du champ n'est pas à elle seule décisive : c'est la **puissance moyenne positive** du modèle collisionnel qui explique le chauffage.
