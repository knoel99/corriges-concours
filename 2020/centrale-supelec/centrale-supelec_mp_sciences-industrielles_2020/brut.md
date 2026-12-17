# Centrale-Supélec MP — Sciences industrielles 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

La voile photovoltaïque de la Seine Musicale suit le soleil par déplacements espacés de 15 minutes. Elle est divisée en deux demi-voiles motorisées indépendamment. L’enjeu est double : effectuer chaque déplacement en moins d’une minute, sans dépasser $0{,}18^\circ/\mathrm{s}$, et maintenir le défaut de position relatif sous 15 mm pour ne pas solliciter la barre de remorquage.

L’épreuve, d’une durée de 4 h avec calculatrice, comporte 31 questions : dimensionnement de la course, essai en boucle ouverte, modélisation mécanique et asservissement de vitesse, puis synchronisation. Les lectures graphiques sont distinguées des valeurs que l’on peut reconstituer à partir du texte.

## Partie I — Introduction

### Q1
#### Solution

La vitesse maximale est la plus grande pente de la courbe d’azimut. Si $s$ est la pente de cette tangente en degrés par heure, alors
$$\Omega_{a\max}=\frac{s}{3600}\quad\text{en degrés par seconde}.$$

Le déplacement de dimensionnement en 15 min est $\varphi_{a\max}\simeq 900\,\Omega_{a\max}$ en degrés. Il s’agit d’une borne supérieure si la vitesse n’est pas constante sur les 900 s.

La courbe de la figure 3 n’est pas conservée dans l’extraction. Un recoupement est possible : la course de 3,20 m citée en III.A.2 correspond, au rayon $R=22{,}750$ m, à un angle $(3{,}20/R)(180/\pi)\simeq 8{,}06^\circ$. En prenant cette course comme ordre de grandeur du déplacement maximal, on obtient les valeurs de dimensionnement suivantes, et non une lecture directe de la tangente :
$$\boxed{\Omega_{a\max}\simeq 9\times10^{-3}\ {}^\circ/\mathrm{s}}$$
$$\boxed{\varphi_{a\max}\simeq 8^\circ}$$

### Q2
#### Solution

L’aire sous le trapèze de vitesse est le déplacement angulaire. Les deux rampes de 3 s ont, ensemble, l’aire d’un rectangle de hauteur $\Omega_{\max}$ et de largeur 3 s :
$$\varphi_{a\max}=\Omega_{\max}(d_{\mathrm{cste}}+3\,\mathrm{s}).$$
Ainsi,
$$\boxed{d_{\mathrm{cste}}=\frac{\varphi_{a\max}}{\Omega_{\max}}-3\,\mathrm{s}}$$
soit environ **42 s** pour la course estimée en Q1.

### Q3
#### Solution

Les deux rampes durent effectivement 6 s au total. Par conséquent,
$$\boxed{d_{\mathrm{totale}}=\frac{\varphi_{a\max}}{\Omega_{\max}}+3\,\mathrm{s}}$$

À $\Omega_{\max}=0{,}18^\circ/\mathrm{s}$, la durée est inférieure à 60 s dès que $\varphi_{a\max}<10{,}26^\circ$. Pour environ $8^\circ$, on trouve **48 s**. **Le profil théorique respecte Id 1.1 et Id 1.2.**

## Partie II — Analyse de la commande en boucle ouverte du déplacement de la voile solaire

### Q4
#### Solution

La figure 9 repère la course terminale de 3,651 m à 49 s : **Id 1.2 est satisfaite**. Sur le rail circulaire, la vitesse angulaire maximale est au moins égale à la vitesse angulaire moyenne depuis le départ :
$$\Omega_{\mathrm{pic}}\ \geq\ \frac{3{,}651}{22{,}750\times49}\frac{180}{\pi}\ {}^\circ/\mathrm{s}
\simeq 0{,}188^\circ/\mathrm{s}.$$
Cette borne dépasse déjà $0{,}18^\circ/\mathrm{s}$. **Id 1.1 n’est pas satisfaite** en boucle ouverte.

### Q5
#### Solution

Sur la figure A, **insérer le capteur de courant en série** dans le circuit d’induit, son sens positif allant de la source vers le moteur. **Brancher le capteur de tension en parallèle** sur les deux bornes d’alimentation du moteur, avec la borne positive du côté où entre le courant positif. Relier les sorties de mesure aux voies d’acquisition correspondantes. Le produit des deux mesures est la puissance électrique absorbée en convention récepteur.

### Q6
#### Solution

Sans vent et avec vent, les déplacements terminaux repérés sont respectivement 3,651 m et 3,633 m. Une fois les deux mouvements achevés, le défaut vaut
$$\boxed{\Delta x_{\mathrm{fin}}=3{,}651-3{,}633=0{,}018\,\mathrm{m}=18\,\mathrm{mm}}$$

Le défaut maximal atteint donc **au moins 18 mm**, contre une limite stricte de 15 mm : **Id 1.5 n’est pas satisfaite**. Les annotations donnent l’écart des plateaux ; sans les tracés, on ne peut pas exclure un maximum transitoire supérieur.

## Partie III — Étude de la commande en vitesse d’un chariot central en boucle fermée

### III.A — Modélisation dynamique de la voile

**III.A.1) Modélisation de la transmission mécanique**

### Q7
#### Solution

Le galet roule **sans glisser** sur le rail fixe. En orientant positivement les vitesses dans le sens de marche, on a $V_{\mathrm{ch}}=(D/2)\omega_r$. Le réducteur donne $\omega_r=K_{\mathrm{red}}\omega_m$, d’où
$$\boxed{V_{\mathrm{ch}}=\frac D2 K_{\mathrm{red}}\omega_m}$$

### Q8
#### Solution

Les trois blocs successifs de la transmission mécanique sont, à conditions initiales nulles :

| Passage | Fonction de transfert |
|---|---:|
| $\Omega_m\longrightarrow\Omega_r$ | $K_{\mathrm{red}}=1/512$ |
| $\Omega_r\longrightarrow V_{\mathrm{ch}}$ | $D/2=0{,}26025\,\mathrm{m}$ |
| $V_{\mathrm{ch}}\longrightarrow X_{\mathrm{ch}}$ | $1/p$ |

### III.A.2) Modélisation des perturbations

**a) Détermination de l’effort du vent sur la demi-voile**

### Q9
#### Solution

La densité d’effort a la direction constante $\vec u$, et non la direction de la normale locale à la sphère. Ainsi,
$$\boxed{\mathrm d\vec F_{\mathrm{vent}}=fR^2\sin\theta\,\mathrm d\theta\,\mathrm d\varphi\,(\cos\alpha\,\vec x_v+\sin\alpha\,\vec y_v)}$$

### Q10
#### Solution

Notons $\vec b$ la direction horizontale du méridien médian $\varphi=0$ et $\beta=(\vec x_v,\vec b)$. Cette notation explicite l’origine azimutale du dessin, non visible dans l’extraction. Avec l’angle polaire correspondant à la surface élémentaire donnée, le bras de levier horizontal a pour longueur $R\sin\theta$. Le produit vectoriel $\overrightarrow{OP}\wedge\mathrm d\vec F_{\mathrm{vent}}$ donne
$$M_z=fR^3\int_0^{\pi/2}\sin^2\theta\,\mathrm d\theta
\int_{-\pi/8}^{\pi/8}\sin(\alpha-\beta-\varphi)\,\mathrm d\varphi.$$
La première intégrale vaut $\pi/4$. Dans la seconde, le terme en $\sin\varphi$ est impair. En posant $K_M=(\pi/2)fR^3\sin(\pi/8)$, il vient
$$\boxed{\vec M_{O,\mathrm{vent}}\cdot\vec z=K_M\sin(\alpha-\beta)}$$

Avec l’azimut sphérique usuel compté depuis $\vec x_v$, c’est **$K_M\sin\alpha$**. Si le méridien médian est repéré depuis $\vec y_v$, c’est **$-K_M\cos\alpha$**. Il s’agit du même moment orienté, maximal en module pour un vent perpendiculaire au plan médian.

### Q11
#### Solution

Comme $\overrightarrow{OC_G}=R\vec y_{C_G}$ et $\vec y_{C_G}\wedge\vec x_{C_G}=-\vec z$, le moment axial du glisseur équivalent est $-RF_{\mathrm{vent}}$. Donc
$$\boxed{F_{\mathrm{vent}}=-\frac{\vec M_{O,\mathrm{vent}}\cdot\vec z}{R}=-\frac{\pi}{2}fR^2\sin(\pi/8)\sin(\alpha-\beta)}$$
Cela donne $-(K_M/R)\sin\alpha$ pour $\vec b=\vec x_v$, ou $(K_M/R)\cos\alpha$ pour $\vec b=\vec y_v$. L’effort est algébrique suivant $\vec x_{C_G}$.

### Q12
#### Solution

Il faut $\alpha=\beta+\pi/2$ modulo $\pi$ : **le vent est tangent au parallèle sur le méridien médian**. Cela correspond à $\alpha=\pi/2$ modulo $\pi$ pour $\vec b=\vec x_v$, ou à $\alpha=0$ modulo $\pi$ pour $\vec b=\vec y_v$. Les deux sens opposés donnent le même module :
$$\boxed{|F_{\mathrm{vent}}|_{\max}=\frac{\pi}{2}fR^2\sin(\pi/8)\simeq 1{,}70\times10^4\,\mathrm N}$$

### b) Détermination du moment de résistance au roulement des galets sur le rail

### Q13
#### Solution

On isole le chariot central avec ses galets. Le théorème de la résultante dynamique projeté sur $\vec z$, où l’accélération est nulle, donne
$$\boxed{F_I+F_J=\left(m_{cc}+\frac{m_v}{2}\right)g}$$
soit $7{,}36\times10^5\,\mathrm N$ pour $g=9{,}81\,\mathrm{m\,s^{-2}}$.

### Q14
#### Solution

Le moment en $I$ est nul. En transportant le glisseur en $C$, on obtient
$$\boxed{\vec M_C=\overrightarrow{CI}\wedge F_I\vec z=-\delta F_I\vec y_{C_G}}$$
La composante verticale de $\overrightarrow{CI}$ n’intervient pas.

### Q15
#### Solution

De même,
$$\vec M_D=-\delta F_J\vec y_{C_G}.$$
En sommant et en utilisant Q13 :
$$\boxed{\vec M_{cc}=-\delta\left(m_{cc}+\frac{m_v}{2}\right)g\,\vec y_{C_G}}$$

### Q16
#### Solution

Le chariot latéral supporte l’autre moitié du poids de la voile, outre son propre poids :
$$\vec M_{cl}=-\delta\left(m_{cl}+\frac{m_v}{2}\right)g\,\vec y_{C_G}.$$
Le couple total vaut donc
$$\boxed{\vec M_{\mathrm{glob}}=-\delta(m_v+m_{cc}+m_{cl})g\,\vec y_{C_G}}$$
Avec une masse totale de 143 000 kg et $\delta=0{,}005$ m, on trouve **$-7{,}01\times10^3\,\mathrm{N\,m}$ suivant $\vec y_{C_G}$**.

### III.A.3) Détermination de l’inertie équivalente de la partie mobile

### Q17
#### Solution

Posons $m_\Sigma=m_v+m_{cc}+m_{cl}$ et $a_m=K_{\mathrm{red}}D/2$. En remplaçant $V_{\mathrm{ch}}$ par $a_m\omega_m$ et $\omega_r$ par $K_{\mathrm{red}}\omega_m$ dans **l’énergie fournie**, puis en identifiant le coefficient de $\omega_m^2/2$, on obtient
$$\boxed{J_{\mathrm{eq}}=m_\Sigma a_m^2+2J_gK_{\mathrm{red}}^2+2J_{mr}}$$
Les facteurs 2 résultent des termes $J_g\omega_r^2$ et $J_{mr}\omega_m^2$ écrits dans l’énoncé. Cette expression donne environ $0{,}076\,\mathrm{kg\,m^2}$.

### III.A.4) Détermination de l’équation dynamique de la voile

### Q18
#### Solution

Prenons $\vec V_{\mathrm{ch}}=V_{\mathrm{ch}}\vec x_{C_G}$ et $\vec\omega_r=\omega_r\vec y_{C_G}$. Notons $M_{\mathrm{glob}}=\vec M_{\mathrm{glob}}\cdot\vec y_{C_G}$, négatif dans le mouvement étudié.

Les poids ont une puissance nulle car les centres de masse se déplacent horizontalement. Les contacts idéaux avec la voie fixe, en roulement sans glissement, et le guidage parfait ne fournissent pas de puissance. Le décalage des réactions normales ajoute cependant le couple de résistance de Q16. La barre, dans son jeu, n’exerce pas d’effort. Restent la puissance du vent et celle de la résistance au roulement :
$$\boxed{P_{\mathrm{ext}\to E/\mathcal R_g}=F_{\mathrm{vent}}V_{\mathrm{ch}}+M_{\mathrm{glob}}\omega_r}$$

### Q19
#### Solution

Les liaisons voile–chariots, les liaisons des galets et les transmissions internes sont parfaites : leurs puissances mutuelles sont nulles. Le stator et le rotor appartiennent tous deux à $E$. Leur interaction électromagnétique fournit le couple $C_m$ à la vitesse relative $\omega_m$. Le second moteur n’est pas commandé et aucun couple de perte interne n’est modélisé. Ainsi,
$$\boxed{P_{\mathrm{int}}=C_m\omega_m}$$

### Q20
#### Solution

Le théorème de l’énergie cinétique donne
$$J_{\mathrm{eq}}\omega_m\dot\omega_m=C_m\omega_m+F_{\mathrm{vent}}a_m\omega_m+M_{\mathrm{glob}}K_{\mathrm{red}}\omega_m.$$
On identifie l’équation ramenée à l’arbre moteur :
$$\boxed{J_{\mathrm{eq}}\dot\omega_m=C_m+AF_{\mathrm{vent}}+BM_{\mathrm{glob}}}$$
où, **pour les composantes algébriques** définies en Q11 et Q18,
$$A=\frac D2 K_{\mathrm{red}}\simeq5{,}08\times10^{-4}\,\mathrm m,$$
$$B=K_{\mathrm{red}}=\frac{1}{512}.$$
Si une entrée est au contraire définie comme le **module positif d’une résistance**, sa contribution doit être soustraite.

### Q21
#### Solution

Dans la zone « Perturbations » de B, placer **$B=K_{\mathrm{red}}$ sur la branche $M_{\mathrm{glob}}$** et **$A=K_{\mathrm{red}}D/2$ sur la branche $F_{\mathrm{vent}}$**. Le sommateur forme
$$C_{\mathrm{pert}}^{\mathrm{alg}}=BM_{\mathrm{glob}}+AF_{\mathrm{vent}}.$$
Ce couple algébrique s’ajoute à $C_m$. Un couple résistant compté positivement est $C_r=-C_{\mathrm{pert}}^{\mathrm{alg}}$.

### III.B — Modélisation de la commande en vitesse d’un chariot central en boucle fermée

### Q22
#### Solution

En notant $R_e=1\,\Omega$ la résistance d’induit pour la distinguer du rayon, les blocs manquants sont les suivants :

| Branche ou passage | Bloc ou opération |
|---|---|
| Adaptation de $\Omega_c$ ; comparateur | $K_a$ ; $\varepsilon=K_a\Omega_c-M$ |
| $\varepsilon\longrightarrow U_c$ | Correcteur $C(p)=C$ à ce stade |
| $U_c\longrightarrow U_m$ | $K_h=110$ |
| Retour de fcem | $E_m=k_e\Omega_m$, à soustraire de $U_m$ |
| $U_m-E_m\longrightarrow I_m$ | $1/(R_e+Lp)$ |
| $I_m\longrightarrow C_m$ | $k_c$ |
| $C_m+C_{\mathrm{pert}}^{\mathrm{alg}}\longrightarrow\Omega_m$ | $1/(J_{\mathrm{eq}}p)$ |
| Retour de mesure $\Omega_m\longrightarrow M$ | $K_{\mathrm{capt}}=1/30$ en unités SI |

Si la partie électrique de l’induit et la conversion en couple occupent une seule case, le bloc est **$k_c/(R_e+Lp)$**.

### Q23
#### Solution

L’écart vaut $\varepsilon(t)=K_a\omega_c(t)-K_{\mathrm{capt}}\omega_m(t)$. Pour qu’il s’annule pour toute vitesse commune non nulle, il faut et il suffit que
$$\boxed{K_a=K_{\mathrm{capt}}=\frac{1}{30}\,\mathrm{V\,s\,rad^{-1}}}$$

### III.C — Étude des performances de la boucle de vitesse non corrigée

### Q24
#### Solution

Pour obtenir le signe moins de la forme demandée, on prend comme entrée le couple résistant positif $C_r$, donc $J_{\mathrm{eq}}p\Omega_m=k_c I_m-C_r$. À consigne nulle, la maille électrique donne
$$(R_e+Lp)I_m=-(k_e+K_h C K_{\mathrm{capt}})\Omega_m.$$
Posons $d_0=k_c(k_e+K_h C K_{\mathrm{capt}})$ avec $C=1$. L’élimination de $I_m$ conduit à
$$\frac{\Omega_m}{C_r}=-\frac{R_e+Lp}{d_0+R_eJ_{\mathrm{eq}}p+LJ_{\mathrm{eq}}p^2}.$$
Dans la forme canonique demandée, les coefficients sont
$$\begin{aligned}
\alpha&=\frac{R_e}{d_0},\\
\tau&=\frac{L}{R_e},\\
\gamma&=\frac{R_eJ_{\mathrm{eq}}}{d_0},\\
\delta&=\frac{LJ_{\mathrm{eq}}}{d_0}.
\end{aligned}$$

**Convention de signe :** si $C_{\mathrm{pert}}$ désigne littéralement $AF_{\mathrm{vent}}+BM_{\mathrm{glob}}$ **ajouté** à $C_m$ comme en Q20, la fonction $\Omega_m/C_{\mathrm{pert}}$ a le signe **plus**. Le transfert précédé de $-$ dans la question est celui de l’entrée résistante opposée.

### Q25
#### Solution

Avec la fonction numérique stable imposée en Q25, le théorème de la valeur finale donne
$$\boxed{\Delta\omega_m(\infty)=\lim_{p\to0}pH_r(p)\frac{C_0}{p}=-\frac{C_0}{25}\ \mathrm{rad\,s^{-1}}}$$
pour $C_0$ en $\mathrm{N\,m}$. La variation permanente n’est pas nulle pour un échelon non nul : **Id 1.4 n’est pas satisfaite**.

### III.C.1) Asservissement avec prise en compte des perturbations

### Q26
#### Solution

Par identification du coefficient de $p^2$ de la FTBO donnée,
$$\omega_0=\frac{1}{\sqrt{1{,}9\times10^{-5}}}\simeq229\,\mathrm{rad\,s^{-1}}.$$
D’où $T_i=1/\omega_0\simeq4{,}36$ ms. Pour $C=1$, $C(j\omega)=1+\omega_0/(j\omega)$. Tracé à porter sur C :

- **Gain :** droite $20\log_{10}(\omega_0/\omega)$ avant $\omega_0$ (pente $-20$ dB/décade), puis horizontale à 0 dB. Les asymptotes se coupent en $(229\,\mathrm{rad\,s^{-1}},0\,\mathrm{dB})$.
- **Phase :** asymptotes $-90^\circ$ puis $0^\circ$. La phase exacte est $\arctan(\omega/\omega_0)-90^\circ$ en degrés ; elle passe par $-45^\circ$ à $\omega_0$. Pour un tracé approché raccordé, relier les deux paliers de $\omega_0/10$ à $10\omega_0$ avec une pente de $+45^\circ$ par décade.

### Q27
#### Solution

Le PI accroît le gain aux basses fréquences sans modifier asymptotiquement le gain aux hautes fréquences pour $C=1$. À $\omega_0$, le second ordre non corrigé a une phase de $-90^\circ$ et le PI apporte $-45^\circ$. La phase corrigée y est donc **$-135^\circ$**. Placer le passage à 0 dB à cette pulsation par le réglage de $C$ donne directement **45° de marge de phase**, tout en conservant l’action intégrale en basse fréquence.

### Q28
#### Solution

À la pulsation de phase $-135^\circ$, soit $\omega_0$, le module de la FTBO corrigée pour $C=1$ vaut
$$|L_1(j\omega_0)|=\frac{1{,}05\sqrt{2}}{5\times10^{-3}\omega_0}\simeq1{,}29.$$
Le gain à abaisser est donc d’environ $+2{,}2$ dB. Le réglage limite est
$$\boxed{C_{\mathrm{lim}}=\frac{1}{|L_1(j\omega_0)|}\simeq0{,}77}$$
Ce calcul reconstitue la lecture du zoom de la figure 16. **On peut prendre $C=0{,}75$** ; pour cette boucle, $0<C\le C_{\mathrm{lim}}$ conduit à une marge d’au moins 45°.

### Q29
#### Solution

Le réglage de Q28 satisfait **Id 1.6**. Le PI a un gain infini en continu : dans la boucle stable, hors saturation, l’effet permanent d’un échelon de couple sur la vitesse est nul. **Id 1.4 est satisfaite** au sens du test de Q25. **Id 1.5 n’est pas établie** : une erreur transitoire de vitesse peut laisser, après intégration, une erreur de déplacement.

## Partie IV — Conclusion

### Q30
#### Solution

La figure 17 concerne un seul mouvement. Si $e_k$ est le décalage de position acquis au cours du cycle $k$, le défaut après $N$ cycles est
$$\Delta x_N=\Delta x_0+\sum_{k=1}^{N}e_k.$$
Une fois les deux moteurs arrêtés, une boucle de vitesse indépendante ne corrige pas le décalage acquis. Des résidus de même signe peuvent donc s’accumuler : pour un résidu répétitif $e$ et un défaut initial nul, la limite est atteinte dès que $N|e|\ge15$ mm. **Un faible écart sur un cycle ne garantit pas Id 1.5 entre les garages ; il faut agir sur le mouvement relatif.** La valeur finale de la courbe 17 ne peut pas être lue dans l’extraction.

### Q31
#### Solution

Le correcteur du chariot 2 reçoit son erreur propre $K_{\mathrm{adapt}}\omega_c-m_2$, augmentée de l’écart de synchronisation $m_1-m_2$. En notant $F_{\mathrm{corr}}[\,\cdot\,]$ l’action du correcteur dynamique :
$$\boxed{u_{c2}(t)=F_{\mathrm{corr}}\!\left[K_{\mathrm{adapt}}\omega_c+m_1-2m_2\right](t)}$$

À gains de capteur identiques, si le moteur 2 est plus lent que le 1, $m_1-m_2>0$ : l’entrée de son correcteur augmente. S’il est plus rapide, elle diminue. À vitesses égales, le terme supplémentaire disparaît. **Le couplage corrige donc dans le sens qui réduit la différence de vitesse**, sans mesurer directement un décalage de position déjà constitué.

## Bilan

Le profil demandé est compatible avec la course solaire, mais le modèle en boucle ouverte dépasse la vitesse autorisée et laisse au moins 18 mm de défaut sous vent dissymétrique. L’asservissement PI rejette un couple constant en régime permanent et permet une marge de phase de 45°. La synchronisation traite le problème distinct de l’accumulation des différences de déplacement ; la garantie des 15 mm sur tout le trajet doit se vérifier sur les positions relatives.
