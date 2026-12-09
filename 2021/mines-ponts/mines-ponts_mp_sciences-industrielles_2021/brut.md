# Mines-Ponts MP — Sciences industrielles 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.2 Astra Max · vitesse non renseignée

## Présentation du sujet

Le bassin de traction du LHEEA permet de remorquer une maquette à vitesse imposée, en eau calme ou sur une houle régulière. L'épreuve dure 3 h, sans calculatrice. Elle comporte trois études : assurer une durée de mesure suffisante sans glissement des roues (Q1 à Q9), régler l'asservissement de vitesse (Q10 à Q17), puis dimensionner l'entraînement hydraulique du batteur à houle (Q18 à Q26).

Les résultats calculables sont distingués des lectures sur le cahier réponses et sur les annexes, non reproduits dans l'extraction.

## 2 — Étude de l'exigence 1.1.1 : « Durée de l'essai »

**2.1 — Détermination de l'accélération minimale**

### Q1
#### Solution

Soit $T_1$ la durée de l'accélération. La décélération a la même durée. L'aire sous le profil de vitesse donne la distance parcourue :

$$X_f-X_0=2\,\frac{V_mT_1}{2}+V_m t_{\rm acq}.$$

On en déduit

$$\boxed{T_1=\frac{X_f-X_0}{V_m}-t_{\rm acq}=5\ \mathrm{s}}$$

puis, puisque $aT_1=V_m$,

$$\boxed{a=\frac{V_m^2}{X_f-X_0-V_m t_{\rm acq}}=1{,}6\ \mathrm{m\,s^{-2}}.}$$

Le palier occupe $80\ \mathrm m$ sur les $120\ \mathrm m$ utiles. Une accélération plus faible ne laisserait pas les dix secondes demandées.

**2.2 — Détermination du facteur de frottement minimal**

### Q2
#### Solution

On note $O_i$ le centre de la roue $i$, $I_i$ son contact avec le rail, $R$ son rayon et $J_R$ son moment d'inertie axial. Le centre $O_1$ est centre d'inertie et $\omega_R=-V_3/R$. Le moment dynamique vaut donc

$$\boxed{\vec\delta_{O_1,1/0}=J_R\dot\omega_R\,\vec z_0=-\frac{J_R a}{R}\,\vec z_0.}$$

Les torseurs extérieurs à (1) sont donnés par leurs deux éléments de réduction :

| Action | Point de réduction | Résultante | Moment au point indiqué |
|---|---|---|---|
| Pesanteur | $O_1$ | $-m_Rg\,\vec y_0$ | $\vec 0$ |
| Plateforme (3), pivot parfait | $O_1$ | $X_{31}\vec x_0+Y_{31}\vec y_0$ | $\vec 0$ |
| Rail (0), contact avec adhérence | $I_1$ | $X_{01}\vec x_0+Y_{01}\vec y_0$ | $\vec 0$ |
| Sortie du réducteur | $O_1$ | $\vec 0$ | $C_R\vec z_0$ |

### Q3
#### Solution

Comme $\overrightarrow{O_1I_1}=-R\vec y_0$, le théorème du moment dynamique en $O_1$, projeté sur $\vec z_0$, donne

$$C_R+R X_{01}=-\frac{J_R a}{R}.$$

La relation énergétique fournie est $-2C_R/R=M_{\rm eq}a$, avec $M_{\rm eq}=m_3+2m_R+2J_R/R^2$. En éliminant $C_R$, on obtient $X_{01}=(M_{\rm eq}/2-J_R/R^2)a$. Pour les deux roues, de mêmes caractéristiques et soumises au même couple :

$$\boxed{X_{01}=X_{02}=\left(\frac{m_3}{2}+m_R\right)a.}$$

### Q4
#### Solution

On isole l'ensemble mobile $\Sigma$. On applique le **théorème du moment dynamique au point du rail coïncidant avec $I_2$, sur $\vec z_0$**. Ce choix élimine toute l'action arrière et la composante tangentielle avant.

Notons $\ell=2\ \mathrm m$ le demi-entraxe et $h_G=1\ \mathrm m$ la hauteur de $G_3$ au-dessus des centres des roues. En transportant au point $I_2$ les moments dynamiques des trois solides, on obtient

$$\boxed{\delta_{I_2,\Sigma/0,z}=-a\left[m_3(R+h_G)+2m_R R+\frac{2J_R}{R}\right].}$$

Les seules actions extérieures sont les poids et les contacts avec le rail. Leurs moments donnent

$$2\ell Y_{01}-\ell(m_3+2m_R)g=\delta_{I_2,\Sigma/0,z}.$$

Ainsi $Y_{01}=(m_3+2m_R)g/2+\delta_{I_2,\Sigma/0,z}/(2\ell)$ : **l'accélération décharge l'avant**.

### Q5
#### Solution

Conserver l'isolement de $\Sigma$ et le même inventaire : trois poids et deux actions de contact du rail. Appliquer le **théorème de la résultante dynamique sur $\vec y_0$**. L'accélération verticale est nulle, donc $Y_{01}+Y_{02}-(m_3+2m_R)g=0$. Utiliser $Y_{01}$ déterminé en Q4 ; la seule inconnue restante est $Y_{02}$.

### Q6
#### Solution

Pour chaque contact maintenu, $Y_{0i}>0$. La loi de Coulomb en adhérence impose $|X_{0i}|\le f_iY_{0i}$. Le coefficient minimal correspond à la limite de cette inégalité :

$$\boxed{f_{i,\min}=\frac{|X_{0i}|}{Y_{0i}}.}$$

Avec $X_{01}=X_{02}=5\,120\ \mathrm N$, $Y_{01}=28\,896\ \mathrm N$ et $Y_{02}=35\,104\ \mathrm N$, on retrouve **0,177 à l'avant et 0,146 à l'arrière**.

### Q7
#### Solution

Dans le bogie réel, la normale sur chaque roue motrice est divisée approximativement par deux, à effort tangentiel inchangé : le rapport d'adhérence requis double. On retient la roue la plus défavorisée et on applique ensuite le coefficient de sécurité :

$$\boxed{f_{\rm requis}=2\times2\times\max(0{,}177\,;\,0{,}146)=0{,}708.}$$

**Choix : bandage en caoutchouc sur rail en acier sec.** Sa borne basse tabulée, 1, est supérieure à 0,708. Le PVC, à 0,5, est insuffisant, de même que l'acier et le Téflon.

**2.3 — Étude du système de levage**

### Q8
#### Solution

En valeurs absolues, les blocs à placer dans l'ordre sont :

| Composant | Entrée → sortie | Gain cinématique |
|---|---|---|
| Roue et vis sans fin | $\omega_{mL}\to\omega_{\rm roue}$ | $n_{\rm vis}/Z_{\rm roue}=2/50$ |
| Réducteur de levage | $\omega_{\rm roue}\to\omega_{\rm pignon}$ | $|k_L|$ |
| Pignon-crémaillère, tige solidaire | $\omega_{\rm pignon}\to V_T$ | $d_{\rm pignon}/2$ |

D'où

$$\boxed{V_T=\frac{d_{\rm pignon}}{2}|k_L|\frac{n_{\rm vis}}{Z_{\rm roue}}|\omega_{mL}|=0{,}080\,|k_L|\ \mathrm{m\,s^{-1}}.}$$

La valeur de la fraction donnant $k_L$ est illisible dans l'extraction.

### Q9
#### Solution

Pour la course $C_T=0{,}01\ \mathrm m$ à vitesse constante,

$$\boxed{T_V=\frac{C_T}{V_T}=\frac{2C_T Z_{\rm roue}}{d_{\rm pignon}|k_L|n_{\rm vis}|\omega_{mL}|}=\frac{0{,}125}{|k_L|}\ \mathrm s.}$$

Pour un rapport $|k_L|=1/N$, le temps en secondes est donc $N/8$. **L'exigence 3.3.2 est satisfaite si ce temps ne dépasse pas le temps admissible.** Le rapport numérique et la borne du cahier des charges ne sont pas lisibles ici.

## 3 — Étude de l'exigence 1.2 : « Garantir un déplacement du chariot à vitesse constante »

**3.1 — Modélisation de l'asservissement en vitesse**

### Q10
#### Solution

En orientant les vitesses de la chaîne de sorte qu'elles soient positives en marche avant, le roulement sans glissement donne

$$\boxed{K_8=R=0{,}25\ \mathrm{m\,rad^{-1}}}$$

pour la roue motrice, et

$$\boxed{K_9=\frac1r\simeq6{,}67\ \mathrm{rad\,m^{-1}}}$$

pour la roue libre. Si les rotations sont algébriques sur $\vec z_0$ comme en Q2, les relations correspondantes portent un signe moins ; il faut alors conserver les signes dans toute la chaîne.

La tension de mesure est $U_{\rm mes}=K_{11}K_{10}K_9 V$. Pour que $K_1V_c-U_{\rm mes}=0$ lorsque $V=V_c$, il faut

$$\boxed{K_1=K_{11}K_{10}K_9\quad [\mathrm{V\,s\,m^{-1}}].}$$

**3.2 — Influence de la perturbation sur la réponse**

### Q11
#### Solution

Posons $D(p)=(1+T_e p)(1+T_m p)$ et $K_{\rm BO}=C K_a K_b K_m$. L'équation de boucle est

$$V=K_b H_m(p)\big[C K_a(V_c-V)-K_cF_{\rm res}\big].$$

Dans l'écriture $V=H_1V_c-H_2F_{\rm res}$, on trouve

$$\boxed{H_1(p)=\frac{K_{\rm BO}}{D(p)+K_{\rm BO}}}$$

et

$$\boxed{H_2(p)=\frac{K_b K_m K_c}{D(p)+K_{\rm BO}}.}$$

La boucle est stable pour $C>0$ : le dénominateur est du second ordre à coefficients positifs. Les réponses permanentes aux deux échelons sont donc

$$\boxed{v_1=\frac{K_{\rm BO}}{1+K_{\rm BO}}V_0,}$$

$$\boxed{v_2=\frac{K_bK_mK_c}{1+K_{\rm BO}}F_0.}$$

La vitesse finale vaut $v_1-v_2$.

### Q12
#### Solution

Les dénominateurs des deux réponses permanentes se simplifient dans leur quotient :

$$\frac{|v_2|}{|v_1|}=\frac{K_c|F_0|}{C K_a |V_0|}.$$

Le rapport doit être au plus égal à 0,1. Avec les données fournies,

$$\boxed{C\ge C_{\rm pert}=\frac{10K_c|F_0|}{K_a|V_0|}=\frac{10\times0{,}1\times400}{1000\times8}=0{,}05.}$$

**3.3 — Choix d'un correcteur**

### Q13
#### Solution

Avec le proportionnel seul, la boucle ouverte est de classe zéro et de gain statique $C K_V$. En l'absence de perturbation, l'écart permanent sur un échelon vaut

$$\boxed{\varepsilon_\infty=\frac{V_0}{1+C K_V}.}$$

**La précision statique parfaite ne peut pas être assurée par un proportionnel de gain fini.** Augmenter $C$ réduit l'écart sans l'annuler. Les critères de marge et de rapidité relèvent d'un réglage, non de cette impossibilité de classe. Le libellé détaillé du critère de précision manque dans l'extrait.

### Q14
#### Solution

Pour $T_i=T_m$, le zéro du PI compense le pôle mécanique, d'où la boucle ouverte corrigée

$$L(p)=\frac{C K_V}{T_m p(1+T_e p)}.$$

À la pulsation de coupure à 0 dB, notée $\omega_c$, la marge de phase est $90^\circ-\arctan(T_e\omega_c)$. Si la marge minimale exigée est $\Phi$, il faut $\omega_c\le\cot(\Phi)/T_e$. La condition de module est $C K_V=T_m\omega_c\sqrt{1+(T_e\omega_c)^2}$. Son membre de droite croît avec $\omega_c$, donc

$$\boxed{0<C\le C_\varphi=\frac{T_m}{K_V T_e}\frac{\cos\Phi}{\sin^2\Phi}.}$$

Numériquement, $C_\varphi=0{,}50\cos\Phi/\sin^2\Phi$. Sur le Bode à $C=1$, on lirait le gain $G_1$ en dB à la phase $-180^\circ+\Phi$, puis $C_\varphi=10^{-G_1/20}$. **La valeur de $\Phi$ de l'exigence 1.2.2 n'est pas fournie dans l'extrait.**

### Q15
#### Solution

En retour unitaire, $\mathrm{FTBF}=L/(1+L)$, soit

$$\boxed{\mathrm{FTBF}(p)=\frac{1}{1+\dfrac{T_m}{C K_V}p+\dfrac{T_m T_e}{C K_V}p^2}.}$$

Par identification à $K_F/(1+2\zeta p/\omega_0+p^2/\omega_0^2)$ :

$$K_F=1,$$

$$\boxed{\omega_0=\sqrt{\frac{C K_V}{T_m T_e}},}$$

$$\boxed{\zeta=\frac12\sqrt{\frac{T_m}{C K_V T_e}}.}$$

### Q16
#### Solution

Le réglage rapide à 5 % du second ordre se situe au voisinage de $\zeta=0{,}7$, à la limite où le premier dépassement tient dans la bande. Plus précisément, $e^{-\pi\zeta/\sqrt{1-\zeta^2}}=0{,}05$ donne $\zeta_5\simeq0{,}69$. On choisit le gain au voisinage de cette limite, du côté $\zeta\ge\zeta_5$ :

$$C=\frac{T_m}{4K_VT_e\zeta^2}.$$

**Réglage de rapidité : $C$ voisin de 0,25** ($0{,}26$ à la limite de dépassement de 5 % ; $0{,}25$ pour $\zeta=1/\sqrt2$). L'amplitude de l'échelon ne modifie pas le temps de réponse relatif du modèle linéaire.

### Q17
#### Solution

La bande à tracer autour de $8\ \mathrm{m\,s^{-1}}$ est $[7{,}6\,;\,8{,}4]\ \mathrm{m\,s^{-1}}$. On cherche la dernière entrée dans cette bande. À défaut de la courbe du cahier réponses, le modèle à $C=0{,}25$ donne, avec $t$ en secondes,

$$v(t)=8\big[1-e^{-t}(\cos t+\sin t)\big]\ \mathrm{m\,s^{-1}}.$$

Le premier dépassement relatif vaut $e^{-\pi}<0{,}05$. La première entrée par $7{,}6\ \mathrm{m\,s^{-1}}$ est donc définitive ; elle vérifie $e^{-t}(\cos t+\sin t)=0{,}05$. D'où

$$\boxed{t_{5\%}\simeq2{,}07\ \mathrm s\quad\text{(prévision du modèle)}.}$$

**Le PI annule l'écart statique et le texte précise que la marge de phase est satisfaite.** La rapidité est conforme si le temps admissible est au moins d'environ $2{,}1\ \mathrm s$ ; la borne de l'annexe 4 manque pour certifier la conformité globale.

## 4 — Étude de l'exigence 2 : « Générer une houle unidirectionnelle régulière »

**4.1–4.2 — Principe du batteur et puissance de l'action de l'eau sur le volet**

### Q18
#### Solution

La fermeture $\overrightarrow{AB}+\overrightarrow{BD}=\overrightarrow{AD}$ donne

$$\lambda\vec x_9=d\vec x_0+b\vec y_0-b\vec y_7.$$

Avec $\vec y_7=-\sin\alpha\,\vec x_0+\cos\alpha\,\vec y_0$, la norme du membre de droite fournit la longueur du vérin :

$$\boxed{\lambda=\sqrt{d^2+2bd\sin\alpha+2b^2(1-\cos\alpha)}.}$$

Puisque $d>0$, le développement limité en $\alpha=0$ donne

$$\boxed{\lambda=d+b\alpha+O(\alpha^2).}$$

### Q19
#### Solution

Dans le modèle linéarisé, $\lambda-d=b\alpha$. Par dérivation :

$$\boxed{\dot\alpha=\frac{\dot\lambda}{b}.}$$

### Q20
#### Solution

Posons $\overrightarrow{AM}=u\vec y_7$. Le champ des vitesses du volet en rotation autour de $A$ donne, à l'approximation de Q19,

$$\boxed{\vec V_{M\in7/0}=-\frac{u}{b}\dot\lambda\,\vec x_7.}$$

Écrivons $\Delta p=c_p\rho\|\vec V_{M\in7/0}\|^2$ : le préfacteur est mal extrait ; $c_p=1/2$ correspond à la pression dynamique usuelle et à la normalisation de puissance retenue en 4.4. Pour $\dot\alpha>0$, la force est dirigée suivant $+\vec x_7$, à l'opposé de la vitesse :

$$\boxed{\mathrm d\vec F=c_p\rho\frac{u^2}{b^2}\dot\lambda^2\,\mathrm dS\,\vec x_7.}$$

Par produit scalaire,

$$\boxed{\mathrm dP=-c_p\rho\frac{u^3}{b^3}\dot\lambda^3\,\mathrm dS.}$$

### Q21
#### Solution

Au voisinage de la verticale, une bande immergée a pour aire $L\,\mathrm du$, avec $0\le u\le h$ à l'ordre retenu. L'intégration de $u^3$ donne $h^4/4$. Pour $\lambda=d+\lambda_0\sin(\omega_Bt)$ et sur l'alternance $\dot\alpha>0$,

$$\boxed{P_{e\to7/0}(t)=-\frac{c_p\rho L h^4}{4b^3}(\lambda_0\omega_B)^3\cos^3(\omega_Bt).}$$

Sur le cycle entier il faut remplacer $\cos^3$ par $|\cos|^3$ car la puissance reste résistante. La puissance maximale **dissipée**, en valeur absolue, est

$$\boxed{|P_{e\to7/0}|_{\max}=\frac{\rho Lh^4}{8b^3}(\lambda_0\omega_B)^3\quad(c_p=1/2).}$$

La puissance de l'eau sur le volet est l'opposé de cette valeur à l'instant le plus défavorable.

**4.3 — Caractéristiques du mouvement pour la houle la plus énergivore**

### Q22
#### Solution

À chaque fréquence $f_H$, conserver les cases pour lesquelles $a_0$ ne dépasse **aucune** des trois limites : débattement, vitesse hydraulique, déferlement. Barrer les autres, puis entourer le plus grand produit $f_Ha_0$ **parmi les cases conservées**.

Le couple annoncé pour la suite, $a_0=0{,}50\ \mathrm m$ et $\omega_H=4\ \mathrm{rad\,s^{-1}}$, correspond à

$$\boxed{f_H a_0=\frac{\omega_Ha_0}{2\pi}\simeq0{,}32\ \mathrm{m\,s^{-1}}.}$$

C'est la valeur déduite du cas retenu, non une lecture de la grille. La figure 12 et le tableau du cahier réponses manquent pour identifier case par case les croix et la valeur tabulée exacte.

### Q23
#### Solution

En régime sinusoïdal permanent, la sortie du système linéaire a la fréquence de l'entrée :

$$\boxed{\lambda^*(t)=\lambda_0^*\sin\big(4t+\arg H(j4)\big).}$$

Si $G_{\rm dB}(4)$ est l'ordonnée de la figure 13 à $4\ \mathrm{rad\,s^{-1}}$, alors

$$\boxed{\lambda_0^*=a_0|H(j4)|=0{,}50\,10^{G_{\rm dB}(4)/20}\ \mathrm m.}$$

La valeur numérique du gain à cette pulsation n'est pas lisible.

**4.4 — Vérification du dimensionnement du vérin et du groupe hydraulique**

### Q24
#### Solution

On isole le volet. Son inertie et son poids sont négligés ; le pivot parfait en $A$ ne développe pas de puissance. En $B$, la tige exerce $-F_V\vec x_0$ au point de vitesse $-V_V\vec x_0$. Le théorème de l'énergie cinétique donne

$$0=F_VV_V+P_{e\to7/0}.$$

La loi en $V_V^3$ compatible avec les données numériques de 4.4 est $|P_{e\to7/0}|=\rho K V_V^3/2$. Ainsi,

$$\boxed{F_V=\frac{\rho K V_V^2}{2}=\frac{6\,000}{2}=3\,000\ \mathrm N.}$$

### Q25
#### Solution

La tige étant traversante, la section utile est annulaire dans les deux chambres :

$$\boxed{S_V=\frac{\pi}{4}(D^2-d^2).}$$

La puissance hydraulique reçue est $\Delta P_V q$ avec $q=S_VV_V$, et la puissance mécanique délivrée est $F_VV_V=\eta_3\Delta P_Vq$. Par conséquent,

$$\boxed{F_{V,\max}=\eta_3\Delta P_{V,\max}S_V\simeq0{,}8\times 50\times10^5\times0{,}01=40\,000\ \mathrm N.}$$

**Le vérin peut fournir l'effort demandé : $40\ \mathrm{kN}>3\ \mathrm{kN}$.**

### Q26
#### Solution

La puissance mécanique à garantir est $s|P_{e\to7/0}|_{\max}$ avec $s=4$. Les rendements en cascade se multiplient. Il faut fournir à l'entrée du groupe

$$\boxed{P_{\rm élec,réelle}=\frac{s|P_{e\to7/0}|_{\max}}{\eta_1\eta_2\eta_3}=\frac{4\times6}{0{,}75\times0{,}5\times0{,}8}=80\ \mathrm{kW}.}$$

**Le groupe de $90\ \mathrm{kW}$ convient**, avec $10\ \mathrm{kW}$ de puissance électrique disponible au-delà du besoin calculé.

## Bilan

Le chariot doit accélérer à au moins $1{,}6\ \mathrm{m\,s^{-2}}$ ; le report de charge vers l'arrière rend la roue avant dimensionnante et conduit au bandage en caoutchouc. Le PI réglé à $C=0{,}25$ donne un gain statique unitaire et une stabilisation calculée en environ $2{,}1\ \mathrm s$. Pour le batteur, l'effort théorique de $3\ \mathrm{kN}$ et la puissance électrique requise de $80\ \mathrm{kW}$ sont compatibles avec le matériel proposé.
