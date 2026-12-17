# Mines-Ponts MP — Sciences industrielles 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/94a442129e2b9760b505409db3da29bec621de7a#diff-1a996521d67f22b51b755bd36a3303383e1523fdd6b86fd18dd4dbbe469f9571) |

## Présentation du sujet

Le bassin de traction du LHEEA permet de remorquer une maquette à vitesse imposée, en eau calme ou sur une houle régulière. L'épreuve dure 3 h, sans calculatrice. Elle comporte trois études : assurer une durée de mesure suffisante sans glissement des roues (Q1 à Q9), régler l'asservissement de vitesse (Q10 à Q17), puis dimensionner l'entraînement hydraulique du batteur à houle (Q18 à Q26).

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

On note $O_i$ le centre de la roue $i$ et $I_i$ son contact avec le rail. Le rayon d'une roue est $R$ et son moment d'inertie axial est $J_R$.

Le roulement sans glissement donne $\omega_R=-V_3/R$. Le moment dynamique au centre d'inertie $O_1$ vaut donc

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
| Réducteur de levage | $\omega_{\rm roue}\to\omega_{\rm pignon}$ | $k_L=1/40$ |
| Pignon-crémaillère, tige solidaire | $\omega_{\rm pignon}\to V_T$ | $d_{\rm pignon}/2$ |

D'où

$$
\begin{aligned}
V_T&=\frac{d_{\rm pignon}}{2}k_L\frac{n_{\rm vis}}{Z_{\rm roue}}|\omega_{mL}|\\
&=0{,}01\times\frac1{40}\times\frac2{50}\times200
 =\boxed{2{,}0\times10^{-3}\ \mathrm{m\,s^{-1}}.}
\end{aligned}
$$

### Q9
#### Solution

Pour la course $C_T=0{,}01\ \mathrm m$ à vitesse constante,

$$T_V=\frac{C_T}{V_T}=\frac{2C_T Z_{\rm roue}}{d_{\rm pignon}k_Ln_{\rm vis}|\omega_{mL}|}.$$

Numériquement, $T_V=0{,}01/(2{,}0\times10^{-3})=5\ \mathrm s$. L'annexe 4 impose $T_V\le 5\ \mathrm s$. **L'exigence 3.3.2 est satisfaite à la limite.**

## 3 — Étude de l'exigence 1.2 : « Garantir un déplacement du chariot à vitesse constante »

**3.1 — Modélisation de l'asservissement en vitesse**

### Q10
#### Solution

Avec les rotations comptées autour de $\vec z_0$, comme en Q2, le roulement sans glissement d'une roue de rayon $R$ donne $V=-R\omega_R$. Pour la roue motrice,

$$\boxed{K_8=-R=-0{,}25\ \mathrm{m\,rad^{-1}}.}$$

Pour la roue libre, le bloc convertit la translation en rotation :

$$\boxed{K_9=-\frac1r\simeq-6{,}67\ \mathrm{rad\,m^{-1}}.}$$

La tension de mesure est $U_{\rm mes}=K_{11}K_{10}K_9 V$. Pour que $K_1V_c-U_{\rm mes}=0$ lorsque $V=V_c$, il faut

$$\boxed{K_1=K_{11}K_{10}K_9\quad [\mathrm{V\,s\,m^{-1}}].}$$

Avec les gains donnés, $K_1=-160\ \mathrm{V\,s\,m^{-1}}$.

**3.2 — Influence de la perturbation sur la réponse**

### Q11
#### Solution

Posons $D(p)=(1+T_e p)(1+T_m p)$ et $K_{\rm BO}=C K_a K_b K_m$. L'équation de boucle est

$$V=K_b H_m(p)\big[C K_a(V_c-V)-K_c(1+T_e p)F_{\rm res}\big].$$

Dans l'écriture $V=H_1V_c-H_2F_{\rm res}$, on trouve

$$\boxed{H_1(p)=\frac{K_{\rm BO}}{D(p)+K_{\rm BO}}}$$

et

$$\boxed{H_2(p)=\frac{K_b K_m K_c(1+T_e p)}{D(p)+K_{\rm BO}}.}$$

La boucle est stable pour $C>0$ : le dénominateur est du second ordre à coefficients positifs. Les réponses permanentes aux deux échelons sont donc

$$\boxed{v_1=\frac{K_{\rm BO}}{1+K_{\rm BO}}V_0,}$$

$$\boxed{v_2=\frac{K_bK_mK_c}{1+K_{\rm BO}}F_0.}$$

La vitesse finale vaut $v_1-v_2$.

### Q12
#### Solution

Les dénominateurs des deux réponses permanentes se simplifient dans leur quotient :

$$\frac{|v_2|}{|v_1|}=\frac{K_c|F_0|}{C K_a |V_0|}.$$

Le rapport doit être au plus égal à 0,1. Avec les données fournies,

$$
\begin{aligned}
C&\ge C_{\rm pert}\\
C_{\rm pert}&=\frac{10K_c|F_0|}{K_a|V_0|}\\
&=\frac{10\times0{,}1\times400}{1000\times8}=0{,}05.
\end{aligned}
$$

**3.3 — Choix d'un correcteur**

### Q13
#### Solution

Avec le proportionnel seul, la boucle ouverte est de classe zéro et de gain statique $C K_N$. En l'absence de perturbation, l'écart permanent sur un échelon vaut

$$\boxed{\varepsilon_\infty=\frac{V_0}{1+C K_N}.}$$

L'exigence 1.2.3 impose un écart statique nul pour l'échelon de $8\ \mathrm{m\,s^{-1}}$. **C'est le seul critère qu'un proportionnel de gain fini ne peut satisfaire par principe.** Augmenter $C$ réduit l'écart sans l'annuler.

### Q14
#### Solution

Pour $T_i=T_m$, le zéro du PI compense le pôle mécanique, d'où la boucle ouverte corrigée

$$L(p)=\frac{C K_N}{T_m p(1+T_e p)}.$$

La marge de phase exigée est d'au moins $45^\circ$. La phase $-90^\circ-\arctan(T_e\omega)$ atteint $-135^\circ$ à $\omega_\varphi=1/T_e=2\ \mathrm{rad\,s^{-1}}$.

Le module décroît avec la pulsation. La coupure à $0\ \mathrm{dB}$ doit donc se produire à $\omega_\varphi$ ou avant, ce qui impose $|L(j\omega_\varphi)|\le 1$.

$$
\begin{aligned}
0&<C\le C_\varphi\\
C_\varphi&=\frac{\sqrt{2}\,T_m}{K_N T_e}\simeq0{,}71.
\end{aligned}
$$

Sur le Bode à $C=1$, le gain à $-135^\circ$ vaut environ $3\ \mathrm{dB}$. On retrouve la borne par $C_\varphi\simeq10^{-3/20}$.

### Q15
#### Solution

En retour unitaire, $\mathrm{FTBF}=L/(1+L)$, soit

$$\boxed{\mathrm{FTBF}(p)=\frac{1}{1+\dfrac{T_m}{C K_N}p+\dfrac{T_m T_e}{C K_N}p^2}.}$$

Par identification à $K_F/(1+2\zeta p/\omega_0+p^2/\omega_0^2)$ :

$$K_F=1,$$

$$\boxed{\omega_0=\sqrt{\frac{C K_N}{T_m T_e}},}$$

$$\boxed{\zeta=\frac12\sqrt{\frac{T_m}{C K_N T_e}}.}$$

### Q16
#### Solution

Comme $1/\omega_0=2T_e\zeta$, on minimise le produit $\zeta(\omega_0 t_{5\%})$ à partir de la figure 10. Le meilleur réglage se lit au pied du saut, vers $\zeta=0{,}69$ à $0{,}70$, où le premier dépassement reste tout juste dans la bande à 5 %.

$$C_{\rm rapid}=\frac{T_m}{4K_NT_e\zeta^2}\simeq0{,}26.$$

Le gain de $0{,}25$ choisi dans le sujet correspond à $\zeta=1/\sqrt2$ et reste proche du réglage optimal. L'amplitude de l'échelon ne modifie pas le temps de réponse relatif du modèle linéaire.

### Q17
#### Solution

La bande à tracer autour de $8\ \mathrm{m\,s^{-1}}$ est $[7{,}6\,;\,8{,}4]\ \mathrm{m\,s^{-1}}$. La courbe du cahier réponses atteint la limite basse vers $2{,}1\ \mathrm s$ et reste ensuite dans la bande.

L'abaque de la figure 10 confirme cet ordre de grandeur. Pour $C=0{,}25$, on a $\omega_0=\sqrt2\ \mathrm{rad\,s^{-1}}$ et $\zeta=1/\sqrt2$. L'ordonnée $\omega_0t_{5\%}$ vaut environ $3$.

$$\boxed{t_{5\%}\simeq\frac3{\sqrt2}\ \mathrm s\simeq2{,}1\ \mathrm s.}$$

L'exigence 1.2 est satisfaite dans le modèle étudié :

- **Rapidité** — $t_{5\%}\simeq2{,}1\ \mathrm s$ est inférieur au seuil de $3\ \mathrm s$.
- **Stabilité** — $C<C_\varphi$ assure la marge de phase de $45^\circ$. La phase de la boucle ouverte reste supérieure à $-180^\circ$ pour toute pulsation finie, donc la marge de gain est infinie et dépasse $12\ \mathrm{dB}$.
- **Précision** — Le gain statique unitaire en boucle fermée donne un écart permanent nul sur l'échelon.

## 4 — Étude de l'exigence 2 : « Générer une houle unidirectionnelle régulière »

**4.1–4.2 — Principe du batteur et puissance de l'action de l'eau sur le volet**

### Q18
#### Solution

La fermeture $\overrightarrow{AB}+\overrightarrow{BD}=\overrightarrow{AD}$ donne

$$\lambda\vec x_9=d\vec x_0+b\vec y_0-b\vec y_7.$$

Avec $\vec y_7=-\sin\theta\,\vec x_0+\cos\theta\,\vec y_0$, la norme du membre de droite fournit la longueur du vérin :

$$\boxed{\lambda=\sqrt{d^2+2bd\sin\theta+2b^2(1-\cos\theta)}.}$$

Puisque $d>0$, le développement limité en $\theta=0$ donne

$$\boxed{\lambda=d+b\theta+O(\theta^2).}$$

### Q19
#### Solution

Dans le modèle linéarisé, $\lambda-d=b\theta$. Par dérivation :

$$\boxed{\dot\theta=\frac{\dot\lambda}{b}.}$$

### Q20
#### Solution

Posons $\overrightarrow{AM}=u\vec y_7$. Le champ des vitesses du volet en rotation autour de $A$ donne, à l'approximation de Q19,

$$\boxed{\vec V_{M\in7/0}=-\frac{u}{b}\dot\lambda\,\vec x_7.}$$

Le sujet donne $\Delta p=\tfrac12\rho\|\vec V_{M\in7/0}\|^2$. Pour $\dot\theta>0$, la force de pression est normale au volet, suivant $+\vec x_7$, à l'opposé de la vitesse :

$$\boxed{\mathrm d\vec F=\frac{\rho}{2}\frac{u^2}{b^2}\dot\lambda^2\,\mathrm dS\,\vec x_7.}$$

Par produit scalaire,

$$\boxed{\mathrm dP=-\frac{\rho}{2}\frac{u^3}{b^3}\dot\lambda^3\,\mathrm dS.}$$

### Q21
#### Solution

Au voisinage de la verticale, une bande immergée a pour aire $l\,\mathrm du$, avec $0\le u\le h$ à l'ordre retenu. L'intégration de $u^3$ donne $h^4/4$. Pour $\lambda=d+\lambda_0\sin(\omega_Bt)$ et sur l'alternance $\dot\theta>0$,

$$\boxed{P_{e\to7/0}(t)=-\frac{\rho l h^4}{8b^3}(\lambda_0\omega_B)^3\cos^3(\omega_Bt).}$$

Sur le cycle entier il faut remplacer $\cos^3$ par $|\cos|^3$ car la puissance reste résistante. La puissance maximale **dissipée**, en valeur absolue, est

$$\boxed{|P_{e\to7/0}|_{\max}=\frac{\rho l h^4}{8b^3}(\lambda_0\omega_B)^3.}$$

La puissance de l'eau sur le volet est l'opposé de cette valeur à l'instant le plus défavorable.

**4.3 — Caractéristiques du mouvement pour la houle la plus énergivore**

### Q22
#### Solution

À chaque fréquence $f_H$, on barre les cases dont la hauteur $a_0$ est au-dessus de la frontière de la zone claire sur la figure 12. Le tableau donne les produits $f_Ha_0$ en $\mathrm{m\,s^{-1}}$.

La valeur à entourer est $0{,}27\ \mathrm{m\,s^{-1}}$, à $0{,}60\ \mathrm{Hz}$ et $0{,}45\ \mathrm m$.

```text
f_H (Hz) →  0,20   0,40   0,60   0,80   1,00   1,20
a_0 (m) ↓
0,55          ×      ×      ×      ×      ×      ×
0,45          ×     0,18  [0,27]   ×      ×      ×
0,35          ×     0,14   0,21    ×      ×      ×
0,25          ×     0,10   0,15   0,20    ×      ×
0,15         0,03   0,06   0,09   0,12   0,15    ×
```

### Q23
#### Solution

En régime sinusoïdal permanent, la sortie du système linéaire a la fréquence de l'entrée :

$$\boxed{\lambda^*(t)=\lambda_0^*\sin\big(4t+\arg H(j4)\big).}$$

Sur la figure 13, le gain à $4\ \mathrm{rad\,s^{-1}}$ est d'environ $-3{,}4\ \mathrm{dB}$. Ainsi,

$$
\begin{aligned}
\lambda_0^*&=a_0\,10^{G_{\rm dB}(4)/20}\\
&\simeq0{,}50\times10^{-3{,}4/20}\ \mathrm m\simeq\boxed{0{,}34\ \mathrm m.}
\end{aligned}
$$

**4.4 — Vérification du dimensionnement du vérin et du groupe hydraulique**

### Q24
#### Solution

On isole le volet. Son inertie et son poids sont négligés ; le pivot parfait en $A$ ne développe pas de puissance. En $B$, la tige exerce $-F_V\vec x_0$ au point de vitesse $-V_V\vec x_0$. Le théorème de l'énergie cinétique donne

$$0=F_VV_V+P_{e\to7/0}.$$

La partie 4.4 donne $P_{e\to7/0}=-\rho K V_V^3/2$. Ainsi,

$$
\begin{aligned}
F_V&=\frac{\rho K V_V^2}{2}\\
&=\frac{1\,000\times1{,}5\times2^2}{2}\ \mathrm N=\boxed{3\,000\ \mathrm N.}
\end{aligned}
$$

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

$$
\begin{aligned}
P_{\text{élec, réelle}}&=\frac{s|P_{e\to7/0}|_{\max}}{\eta_1\eta_2\eta_3}\\
&=\frac{4\times6}{0{,}75\times0{,}5\times0{,}8}\ \mathrm{kW}
 =\boxed{80\ \mathrm{kW}.}
\end{aligned}
$$

**Le groupe de $90\ \mathrm{kW}$ convient**, avec $10\ \mathrm{kW}$ de puissance électrique disponible au-delà du besoin calculé.

## Bilan

Le chariot doit accélérer à au moins $1{,}6\ \mathrm{m\,s^{-2}}$ ; le report de charge vers l'arrière rend la roue avant dimensionnante et conduit au bandage en caoutchouc. Le PI réglé à $C=0{,}25$ donne un gain statique unitaire et une stabilisation calculée en environ $2{,}1\ \mathrm s$. Pour le batteur, l'effort théorique de $3\ \mathrm{kN}$ et la puissance électrique requise de $80\ \mathrm{kW}$ sont compatibles avec le matériel proposé.
