# Mines-Ponts PSI — Physique 2 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3485a6027e0a78ec1a1c825a6662685fc3da3cf5#diff-55c206600c238739bd2c688890b6b76433e3f28527f3f003439aaff197cc0c17) |

## Présentation du sujet

L'épreuve étudie un capteur inductif de position à transformateur différentiel, le LVDT. Les parties I et II relient la position du noyau aux flux magnétiques puis aux tensions secondaires. La partie III étudie la production de l'excitation sinusoïdale. La partie IV applique la mesure de position à un accéléromètre à masse sismique. L'épreuve comporte 38 questions, à traiter en quatre heures sans calculatrice.

## Partie I — Étude de l'état de référence

### Q1
#### Solution

Dans l'ARQP magnétique, le courant de déplacement est négligé devant le courant de conduction. L'équation de Maxwell-Ampère s'écrit

$$\boxed{\operatorname{rot}\vec H=\vec j_{\mathrm{libre}}}$$

où $\vec j_{\mathrm{libre}}$ est la densité volumique de courant libre, ici le courant de conduction des bobinages, en $\mathrm{A\,m^{-2}}$. Pour tout contour fermé orienté $\mathcal C$, bord d'une surface $\Sigma$ orientée suivant la règle de la main droite, le théorème de Stokes donne

$$\boxed{\oint_{\mathcal C}\vec H\cdot\mathrm d\vec\ell
=\iint_\Sigma\vec j_{\mathrm{libre}}\cdot\mathrm d\vec S}$$

Le second membre est la somme algébrique des courants libres enlacés, comptés avec leur multiplicité.

### Q2
#### Solution

L'équation de Maxwell-Thomson est $\operatorname{div}\vec B=0$. Par le théorème de la divergence,

$$\boxed{\oiint_{\partial V}\vec B\cdot\mathrm d\vec S=0}$$

Le flux de $\vec B$ est donc le même à travers deux surfaces de même bord orienté. En particulier, il se conserve d'une section à l'autre d'un tube de champ.

### Q3
#### Solution

Lorsque le noyau est centré, le plan $z=0$ est un plan de symétrie des matériaux et des courants azimutaux du primaire. Le champ magnétique est un vecteur axial : sur un plan de symétrie des courants, il est normal au plan. Ainsi **$\vec B$ est porté par $\vec u_z$** partout dans ce plan où le champ est non nul.

### Q4
#### Solution

L'invariance par rotation autour de $Oz$ rend les composantes cylindriques indépendantes de $\theta$. Tout plan méridien est un plan d'antisymétrie des courants azimutaux ; le champ magnétique y est tangent. Ainsi $B_\theta=0$ et

$$\boxed{\vec B(M)=B_r(r,z)\vec u_r+B_z(r,z)\vec u_z}$$

Sur l'axe, la symétrie de révolution impose en outre une composante transversale nulle.

### Q5
#### Solution

**Oui.** Sur la figure 3, les lignes qui traversent le plan médian y ont une tangente parallèle à $Oz$, comme en Q3. Les lignes représentées restent dans le plan de coupe méridien, ce qui est compatible avec $B_\theta=0$ en Q4. Les tracés se correspondent par réflexion de part et d'autre de $z=0$.

### Q6
#### Solution

La réflexion par le plan médian échange $z$ et $-z$. Pour le vecteur axial $\vec B$, cette réflexion conserve la composante normale au plan et change le signe des composantes tangentielles. Ainsi, à $r$ fixé,

$$\boxed{B_z(r,-z)=B_z(r,z)}$$

$$\boxed{B_r(r,-z)=-B_r(r,z)}$$

La composante axiale est paire, la composante radiale impaire.

### Q7
#### Solution

Pour $i_p>0$ entrant par la borne homologue, la ligne est orientée vers les $z$ croissants dans le noyau, puis revient par la culasse.

```text
r ↑             culasse   ← ← ←
                    ↘               ↗
                 noyau   → → →            z →
```

Dans le noyau, $B_z>0$. Là où la ligne converge vers l'axe à gauche, $B_r<0$ ; là où elle s'en écarte à droite, $B_r>0$. Au plan médian, $B_r=0$.

### Q8
#### Solution

À une face d'extrémité du noyau, la direction radiale est tangentielle. En l'absence de courant libre surfacique, $H_r$ est continu. En passant du fer au milieu non magnétique,

$$\boxed{B_{r,\mathrm{ext}}=\frac{B_{r,\mathrm{fer}}}{\mu_r}}$$

Pour un champ fini dans le fer, $B_{r,\mathrm{ext}}$ tend donc vers zéro juste à l'extérieur de chacune des deux faces. La composante normale $B_z$, elle, est continue.

Sur la figure 3, on observe aussi des lignes presque radiales entre le flanc cylindrique du noyau et la paroi intérieure de la culasse, au voisinage immédiat de ces interfaces. La composante tangentielle qui s'annule à ces parois du côté non magnétique est alors **$B_z$**.

### Q9
#### Solution

Le profil axial en trait plein de la figure 5 varie peu près de son maximum en $z=0$. Dans la même région, les lignes de la figure 3 sont presque parallèles à $Oz$ et leur écartement varie peu. Le champ est donc presque axial et le flux conservé dans un tube de champ traverse des sections d'aire presque constante. Ces observations justifient l'approximation locale $\vec B\simeq B_z(0,0)\vec u_z$.

### Q10
#### Solution

Vers les extrémités du noyau, les lignes s'inclinent et une partie du flux gagne latéralement la culasse. Pour le flux axial $\Phi_z(z)$ à travers un disque de rayon $a$ dans le noyau, la conservation du flux sur une tranche donne

$$\frac{\mathrm d\Phi_z}{\mathrm dz}=-2\pi a B_r(a^-,z)$$

Du côté $z>0$, un flux radial sortant accompagne donc une diminution du flux axial. L'épanouissement des lignes explique la baisse de $B_z$ ; le phénomène est symétrique du côté $z<0$.

### Q11
#### Solution

D'après H1 à H3, une spire en regard du noyau enlace le flux $SKi_p$ ; une spire hors recouvrement n'enlace pas de flux axial. Pour une longueur de recouvrement $\ell$, le flux totalisé est $n\ell SKi_p$.

En position centrée, la figure 1 donne la même longueur de recouvrement $L_{\max}$ pour les deux secondaires. Leurs mutuelles $M_1$ et $M_2$ sont donc égales à

$$\boxed{M_0=nL_{\max}SK}$$

### Q12
#### Solution

À vide au secondaire, l'impédance primaire est $R_p+\mathrm j\omega L_p$. Si $I_p$ est l'amplitude du courant et $U_{\mathrm{sec}}$ celle de la tension d'un secondaire,

$$I_p=\frac{U_p}{\sqrt{R_p^2+(\omega L_p)^2}}$$

$$U_{\mathrm{sec}}=\omega M_0 I_p$$

Avec $U_{\mathrm{sec}}=1{,}5\,\mathrm V$, $U_p=10\,\mathrm V$ et $\omega=2\pi f\simeq 3{,}0\times10^4\,\mathrm{s^{-1}}$ suivant l'approximation fournie, on trouve

$$\boxed{M_0=\frac{U_{\mathrm{sec}}}{\omega U_p}\sqrt{R_p^2+(\omega L_p)^2}\simeq 1{,}0\,\mathrm{mH}}$$

## Partie II — Déplacement du noyau

On note désormais $z$ le déplacement du centre du noyau. Sur la figure 2, le secondaire 1 est à gauche, le secondaire 2 à droite et l'axe $Oz$ est orienté vers la droite.

### Q13
#### Solution

En position centrée, le noyau déborde du primaire d'au moins $L_{\max}$ de chaque côté (figure 1). Toutes les $N_p$ spires primaires restent donc en regard du noyau pour $|z|<L_{\max}$, comme sur les figures 2 et 6. Dans le modèle où $B_m=Ki_p$ est conservé, le flux propre totalisé est $N_pSKi_p$. Ainsi

$$\boxed{L_p=N_pSK}$$

### Q14
#### Solution

Le recouvrement du secondaire 1 passe de $L_{\max}$ à $L_{\max}-z$. La mutuelle étant proportionnelle à ce recouvrement,

$$\boxed{M_1(z)=M_0\left(1-\frac{z}{L_{\max}}\right)}$$

### Q15
#### Solution

Le secondaire 2 gagne la longueur perdue par le secondaire 1 :

$$\boxed{M_2(z)=M_0\left(1+\frac{z}{L_{\max}}\right)}$$

La somme des mutuelles reste égale à $2M_0$.

### Q16
#### Solution

À position fixée et secondaires ouverts, le flux orienté par le sens du courant entrant à la borne pointée vaut $M_j i_p$. Sur la figure 2, la flèche de $u_j$ pointe de la borne pointée vers la borne extérieure. Avec cette convention, la loi de Faraday donne $u_j=-M_j\,\mathrm di_p/\mathrm dt$. On obtient

$$\boxed{u_s=-\frac{2M_0z}{L_{\max}}\frac{\mathrm di_p}{\mathrm dt}}$$

La constante demandée vaut **$\lambda=-2$**. Si $z$ varie sensiblement pendant la mesure, la dérivation du flux différentiel ajoute le terme $-2M_0i_p\dot z/L_{\max}$.

### Q17
#### Solution

Pour $i_p=I_p\sin(\omega t+\varphi)$, l'amplitude de la tension utile est

$$\boxed{A(z)=\frac{2M_0\omega I_p}{L_{\max}}|z|}$$

```text
          A ↑
            │
        ╲   │   ╱
         ╲  │  ╱
          ╲ │ ╱
           ╲│╱
────────────●───────────→ z
            0
```

Les deux positions opposées donnent des tensions en opposition de phase. Par rapport à $\mathrm di_p/\mathrm dt$, $u_s$ est en opposition de phase pour $z>0$ et en phase pour $z<0$.

Un redresseur suivi d'un filtre passe-bas donne une tension proportionnelle à $A$. Pour mesurer le déplacement signé, on peut multiplier $u_s$ par la référence $\cos(\omega t+\varphi)$ et filtrer par un passe-bas. Cette **détection synchrone** donne une tension moyenne $-M_0\omega I_p z/L_{\max}$.

## Partie III — Conditionnement du signal

Sur la figure 8, la sortie du comparateur est reliée à l'entrée de l'inverseur par le fil de retour, donc $v_e=v_s$.

### Q18
#### Solution

L'ALI idéal a un gain différentiel en boucle ouverte infini, des courants d'entrée nuls et une impédance de sortie nulle. En régime linéaire, $v_+=v_-$ ; en saturation, la sortie prend l'une des valeurs $\pm V_{\mathrm{sat}}$.

**A1 et A2** ont une contre-réaction sur l'entrée inverseuse. A2 reste en régime linéaire car son seuil de basculement vérifie $E<V_{\mathrm{sat}}$ (Q20). A1 fonctionne en régime linéaire si $R_2<R_1$. Sa sortie atteint juste les rails pour $R_2=R_1$ et est écrêtée si $R_2>R_1$, puisque $|v_e|=V_{\mathrm{sat}}$ dans la boucle (Q19). **A3**, à réaction positive, commute entre les deux saturations.

### Q19
#### Solution

En régime linéaire, les nœuds inverseurs de A1 et A2 sont à la masse virtuelle. La loi des nœuds en A1 avec $R_1$ à l'entrée et $R_2$ en retour, puis en A2 avec la résistance $R$ et le condensateur $C$, donne

$$\boxed{v_1=-\frac{R_2}{R_1}v_e}$$

$$\boxed{\frac{\mathrm dv_2}{\mathrm dt}=-\frac{v_1}{RC}}$$

La première relation s'applique tant que la valeur calculée est comprise entre les rails. Dans la boucle, en tenant compte de leur effet, on a $v_1=-g v_s$ avec $g=\min(R_2/R_1,1)$. La seconde relation s'intègre en tenant compte de la tension initiale du condensateur.

### Q20
#### Solution

Dans le pont d'A3, $R_3$ est reliée à la masse et $R_4$ à la sortie. On pose $\beta=R_3/(R_3+R_4)$ et $E=\beta V_{\mathrm{sat}}$.

La tension différentielle du comparateur vaut $\beta v_s-v_2$. La saturation haute persiste tant que $v_2<E$. La saturation basse persiste tant que $v_2>-E$. Dans l'intervalle entre seuils, l'état dépend de l'histoire.

```text
v_s ↑
+V_sat ─────────┬──────────→──────────┐
                ↑                     ↓
−V_sat          └──────────←──────────┴─────────
               −E                    +E       v₂ →
```

À la montée, la sortie passe de $+V_{\mathrm{sat}}$ à $-V_{\mathrm{sat}}$ en $+E$ ; à la descente, elle remonte en $-E$. Hors du cycle, $v_2<-E$ impose la saturation haute, $v_2>E$ la saturation basse.

### Q21
#### Solution

Avec le gain effectif $g$ de Q19, on a $\dot v_2=g v_s/(RC)$. La pente a pour module $q=gV_{\mathrm{sat}}/(RC)$.

En partant du seuil bas, $v_2$ monte de $-E$ à $+E$ lorsque $v_s=+V_{\mathrm{sat}}$, puis redescend lorsque $v_s=-V_{\mathrm{sat}}$.

Les obliques représentent $v_2$ et les paliers extrêmes, $v_s$.

```text
+V_sat  ┌───────────────────┐                   ┌── v_s
+E      │                   ●                   │
        │              ╱    │    ╲              │
 0      │         ╱         │         ╲         │
        │    ╱              │              ╲    │
−E      ●                   │                   ●
−V_sat                      └───────────────────┘
        0                  T/2                  T   t →
```

À $T$, $v_s$ repasse en saturation haute. **La tension triangulaire est $v_t=v_2$.** Une demi-période correspond au parcours $2E$ à la vitesse $q$. Lorsque $R_2\leq R_1$, on obtient

$$\boxed{T=4RC\,\frac{R_1}{R_2}\frac{R_3}{R_3+R_4}}$$

Si $R_2>R_1$, la même formule s'applique avec le facteur $R_1/R_2$ remplacé par $1$, car $g=1$.

### Q22
#### Solution

Pour les résistances égales deux à deux, $g=1$ et $\beta=1/2$. Alors $T=2RC$ et

$$\boxed{C=\frac{1}{2Rf}=2{,}5\times10^{-7}\,\mathrm F}$$

On peut laisser $C$ accessible à l'utilisateur ou rendre $R$ réglable. La fréquence varie alors sans modifier les seuils.

L'amplitude est fixée par le pont et la tension de saturation :

$$\boxed{E=\frac{R_3}{R_3+R_4}V_{\mathrm{sat}}}$$

On peut agir sur le rapport $R_3/R_4$ ou sur $V_{\mathrm{sat}}$. Pour obtenir $E/V_{\mathrm{sat}}=0{,}22$, il faut $R_3/R_4=0{,}22/0{,}78$, soit environ $0{,}28$.

Pour $V_{\mathrm{sat}}=15\,\mathrm V$, **$E=3{,}3\,\mathrm V$**.

### Q23
#### Solution

Sur la figure 9, le triangle croît linéairement de $0$ à $E$ entre $\theta=0$ et $\theta=1/4$. Ainsi

$$\boxed{v_t(\theta)=4E\theta}$$

### Q24
#### Solution

Les deux diodes opposées de la première cellule ont des tensions directes opposées. Elles ne peuvent être toutes deux à $+U_s$ puisque $U_s>0$.

Pour une sortie positive, si le courant dans $r_1$ est nul, la tension de la cellule vaut $v_s$. Le blocage est possible jusqu'à $U_s$ inclus. Au-delà, la diode orientée dans le sens passant impose sa chute $U_s$, d'où $i_1=(v_s-U_s)/r_1>0$. Ainsi

$$\boxed{U_1=U_s}$$

### Q25
#### Solution

La voie passante de sens positif de la deuxième cellule comporte deux chutes $U_s$ en série. Le courant dans $r_2$ est nul jusqu'à $2U_s$ inclus, puis vaut $(v_s-2U_s)/r_2$. Ainsi

$$\boxed{U_2=2U_s}$$

### Q26
#### Solution

La troisième cellule est un écrêteur : dès que sa chaîne positive de trois diodes conduit, elle fixe directement la tension de sortie à $3U_s$. Une tension supérieure est incompatible avec la loi des diodes. Ce plafond est atteint si l'entrée fournit le courant nécessaire, ce qui est vérifié en Q31 pour le dimensionnement retenu. Donc

$$\boxed{V_{\max}=3U_s=2{,}1\,\mathrm V}$$

### Q27
#### Solution

La pente du triangle par rapport à $\theta$ vaut $4E$. Celle de $s(\theta)=3U_s\sin(2\pi\theta)$ à l'origine vaut $6\pi U_s$. L'égalité des pentes impose

$$\boxed{\frac{E}{U_s}=\frac{3\pi}{2}}$$

### Q28
#### Solution

Sur la première branche positive, toutes les cellules sont bloquées. À sortie ouverte, aucun courant ne traverse $r_0$. Ainsi $v_s=v_t=4E\theta$. Le premier seuil est atteint pour

$$\boxed{\theta_1=\frac{U_s}{4E}=\frac{1}{6\pi}}$$

### Q29
#### Solution

Seule la branche de $r_1$ conduit. La loi des nœuds donne $(v_t-v_s)/r_0=(v_s-U_s)/r_1$. Par suite,

$$v_s=\frac{r_1v_t+r_0U_s}{r_1+r_0}$$

En posant $\rho_1=r_0/r_1$ et en remplaçant $v_t$ par $4E\theta$, on obtient

$$\boxed{v_s(\theta)=\frac{4E\theta+\rho_1 U_s}{1+\rho_1}}$$

La pente à droite de $\theta_1$ est $4E/(1+\rho_1)$. Celle du sinus est $4E\cos(2\pi\theta_1)$, avec $2\pi\theta_1=1/3$ en radians. D'où

$$\boxed{\rho_1=\frac{1}{\cos(1/3)}-1}$$

En posant $v_s=2U_s$ dans l'expression affine, il vient $\theta_2=(2+\rho_1)\theta_1$. Ainsi $\theta_2=\alpha\theta_1$ avec

$$\boxed{\alpha=1+\frac{1}{\cos(1/3)}}$$

### Q30
#### Solution

Les deux branches résistives conduisent. Avec $\rho_2=r_0/r_2$, la loi des nœuds s'écrit

$$\frac{v_t-v_s}{r_0}=\frac{v_s-U_s}{r_1}+\frac{v_s-2U_s}{r_2}$$

Il en résulte

$$\boxed{v_s(\theta)=\frac{4E\theta+(\rho_1+2\rho_2)U_s}{1+\rho_1+\rho_2}}$$

L'ajustement de la pente à droite de $\theta_2$ donne $\rho_2=1/\cos(2\pi\theta_2)-1-\rho_1$. En posant $v_s=3U_s$, on obtient $\theta_3=(3+2\rho_1+\rho_2)\theta_1\simeq0{,}18$.

### Q31
#### Solution

Au-delà de $\theta_3$, la prolongation de la branche affine dépasserait $3U_s$. Pour $v_s=3U_s$, le courant disponible pour la chaîne d'écrêtage est

$$i_3=\frac{4E\theta-3U_s}{r_0}-\frac{2U_s}{r_1}-\frac{U_s}{r_2}$$

Il est nul en $\theta_3$ et strictement croissant. La chaîne conduit donc effectivement ensuite :

$$\boxed{v_s(\theta)=3U_1\qquad(\theta_3<\theta<1/4)}$$

### Q32
#### Solution

**Ajouter des branches symétriques à seuils intermédiaires**, par exemple avec des diodes polarisées et des résistances série adaptées. Chaque nouvelle branche diminue la pente au-delà de son seuil. On peut ainsi mieux approcher la pente décroissante du sinus dans le premier quart de période et retarder l'arrivée sur le plateau, sans rompre la symétrie de l'alternance négative.

## Partie IV — Exemple d'utilisation de ce capteur : un accéléromètre asservi

### IV.A — Première étude : le boîtier est immobile

Le coefficient de frottement fluide est noté $\lambda$. On désigne par $Z_0$ l'abscisse relative de $G$ pour laquelle le ressort est à sa longueur à vide.

### Q33
#### Solution

À secondaires ouverts, l'énergie magnétique du système linéaire est $W_m=L_pi_p^2/2$. En la dérivant par rapport à $z$ à courant primaire fixé, on obtient

$$\boxed{\begin{aligned}
F_{\mathrm{em},z}&=\left(\frac{\partial W_m}{\partial z}\right)_{i_p}\\
&=\frac12 i_p^2\frac{\mathrm dL_p}{\mathrm dz}\\
&=0.
\end{aligned}}$$

En effet, $L_p$ est constante dans la course utile d'après Q13. La symétrie exclut une résultante transversale.

### Q34
#### Solution

Le poids n'a pas de composante sur l'axe de translation. Les forces axiales sont le rappel $-k(Z-Z_0)$ et le frottement $-\lambda\dot Z$. Dans le référentiel terrestre, pour le boîtier fixe,

$$\boxed{m\ddot Z+\lambda\dot Z+k(Z-Z_0)=0}$$

### Q35
#### Solution

À l'équilibre, le ressort n'exerce aucune force et sa longueur vaut $\ell_0$. Dans le modèle où l'on repère son extrémité mobile par $G$, on a **$Z_0=\ell_0$**.

Si l'on tient compte de l'écart fixe $d$ entre $G$ et l'attache située au-dessous de lui sur le dessin, la longueur du ressort vaut $Z-d$ et $Z_0=\ell_0+d$.

Le noyau est solidaire de la masse et les axes $Z$ et $z$ sont orientés dans le même sens sur la figure 12. Le réglage du zéro donne

$$\boxed{z=Z-Z_0}$$

### Q36
#### Solution

L'équation caractéristique en $Z-Z_0$ est $mp^2+\lambda p+k=0$. Le retour sans oscillation nécessite des racines réelles négatives, soit $\lambda^2\geq4mk$ pour $\lambda>0$. La valeur minimale correspond au régime critique.

$$\boxed{\lambda_{\min}=2\sqrt{mk}}$$

Pour un lâcher sans vitesse, le retour est alors monotone.

### IV.B — Étude simplifiée du boîtier mobile

### Q37
#### Solution

Par composition des translations, avec $\gamma_1=\ddot Z_1$,

$$\vec v_G=(v_1+\dot Z)\vec u_Z$$

$$\vec a_G=(\gamma_1+\ddot Z)\vec u_Z$$

Le frottement dépend toujours de la vitesse **relative** $\dot Z$. La deuxième loi de Newton donne

$$\boxed{m\ddot Z+\lambda\dot Z+k(Z-Z_0)=-m\gamma_1}$$

Pour une accélération $\gamma_1$ constante, les positions d'équilibre relatif sont

$$\boxed{Z'_0=Z_0-\frac{m}{k}\gamma_1}$$

$$\boxed{z'_0=-\frac{m}{k}\gamma_1}$$

La lecture finale indique **l'accélération algébrique du boîtier**, après étalonnage, et non sa vitesse.

### Q38
#### Solution

Avec la convention de l'énoncé, la commande applique $F_Z=\beta V_{\mathrm{out}}$ et $V_{\mathrm{out}}=K_{s0}z$. Comme $z=Z-Z_0$, la raideur effective est

$$k_{\mathrm{eff}}=k-\beta K_{s0}$$

En ajoutant la force motrice au bilan de Q37, on obtient

$$\boxed{m\ddot Z+\lambda\dot Z+k_{\mathrm{eff}}(Z-Z_0)=-m\gamma_1}$$

$$\boxed{m\ddot z+\lambda\dot z+k_{\mathrm{eff}}z=-m\gamma_1}$$

Pour $\gamma_1$ constante et $k_{\mathrm{eff}}>0$, l'équilibre est stable et

$$\boxed{z_{\mathrm{eq}}=-\frac{m}{k_{\mathrm{eff}}}\gamma_1}$$

$$\boxed{V_{\mathrm{out,eq}}=-\frac{mK_{s0}}{k_{\mathrm{eff}}}\gamma_1}$$

La tension finale est donc une **mesure électrique signée de l'accélération**.

À raideur effective fixée, le taux de décroissance du transitoire vaut $\lambda/(2m)$ en régime oscillant. En régime apériodique, il est donné par l'opposé du pôle lent,

$$-p_{\mathrm{lent}}=\frac{2k_{\mathrm{eff}}}{\lambda+\sqrt{\lambda^2-4mk_{\mathrm{eff}}}}$$

Le taux augmente jusqu'au régime critique, puis décroît. Le retour est donc le plus rapide à l'échelle de la décroissance du transitoire pour

$$\boxed{\lambda_{\mathrm{crit}}=2\sqrt{m(k-\beta K_{s0})}}$$

Ce réglage est compatible avec $\lambda>\lambda_{\min}$ si $\beta K_{s0}<0$, ce qui correspond à une commande de rappel. Le pôle double vaut $-\lambda_{\mathrm{crit}}/(2m)$ et le temps caractéristique est **$\tau=2m/\lambda_{\mathrm{crit}}$**.

Pour un échelon d'accélération depuis le repos, l'erreur relative au déplacement final vaut $(1+t/\tau)e^{-t/\tau}$ en module. Le temps de réponse à $5\,\%$ est **$t_{5\,\%}\simeq4{,}7\tau$**.

## Bilan

Le déplacement conserve la somme des mutuelles mais fait varier leur différence linéairement. Une mesure d'amplitude seule donne $|z|$ ; la phase ou la comparaison des deux tensions secondaires restitue le signe. Le rapport différence sur somme élimine le facteur commun d'excitation. Dans l'accéléromètre, l'accélération constante impose un déplacement relatif opposé à celle-ci dans l'axe mécanique ; la force commandée modifie la raideur et permet de régler la dynamique de la mesure.
