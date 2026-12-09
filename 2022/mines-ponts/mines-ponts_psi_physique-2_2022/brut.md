# Mines-Ponts PSI — Physique 2 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.2 Astra Max · vitesse non renseignée

## Présentation du sujet

L'épreuve étudie un capteur inductif de position à transformateur différentiel, le LVDT. Les parties I et II relient la position du noyau aux flux magnétiques puis aux tensions secondaires. La partie III étudie la production de l'excitation sinusoïdale. La partie IV applique la mesure de position à un accéléromètre à masse sismique. L'épreuve comporte 38 questions, à traiter en quatre heures sans calculatrice.

L'extrait fourni contient les légendes, mais pas les dessins des figures. Les conventions de recouvrement, de branchement et d'orientation nécessaires sont donc explicitées ci-dessous.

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

La cartographie compatible avec Q3 et Q4 présente des lignes contenues dans les plans méridiens, **perpendiculaires au plan médian lorsqu'elles le traversent**. Dans la coupe, leurs tangentes doivent donc être parallèles à $Oz$ à l'abscisse $z=0$, et les tracés de part et d'autre doivent être symétriques. Ce sont les critères de compatibilité ; la légende seule ne permet pas de contrôler le dessin numérique.

### Q6
#### Solution

La réflexion par le plan médian échange $z$ et $-z$. Pour le vecteur axial $\vec B$, cette réflexion conserve la composante normale au plan et change le signe des composantes tangentielles. Ainsi, à $r$ fixé,

$$\boxed{B_z(r,-z)=B_z(r,z)}$$

$$\boxed{B_r(r,-z)=-B_r(r,z)}$$

La composante axiale est paire, la composante radiale impaire.

### Q7
#### Solution

Pour $i_p>0$ entrant par la borne homologue, la ligne est orientée vers les $z$ croissants dans le noyau, puis revient par la culasse. Dans un demi-plan méridien, son parcours est :

**entrée vers l'axe côté $z<0$ → traversée axiale du noyau → sortie vers la culasse côté $z>0$ → retour par la culasse.**

Dans le noyau, $B_z>0$. Là où la ligne converge vers l'axe à gauche, $B_r<0$ ; là où elle s'en écarte à droite, $B_r>0$. Au plan médian, $B_r=0$.

### Q8
#### Solution

À une face d'extrémité du noyau, la direction radiale est tangentielle. En l'absence de courant libre surfacique, $H_r$ est continu. En passant du fer au milieu non magnétique,

$$\boxed{B_{r,\mathrm{ext}}=\frac{B_{r,\mathrm{fer}}}{\mu_r}}$$

Pour un champ fini dans le fer, $B_{r,\mathrm{ext}}$ tend donc vers zéro juste à l'extérieur de chacune des deux faces. La composante normale $B_z$, elle, est continue.

Le même effet est à rechercher aux autres interfaces fer–milieu non magnétique sans nappe de courant : du côté non magnétique, les lignes arrivent normalement au fer parfait. Sur une paroi cylindrique coaxiale, c'est alors **$B_z$**, et non $B_r$, qui s'annule à la paroi.

### Q9
#### Solution

Les indices à réunir sont un **plateau de $B_z$ sur l'axe** autour de $z=0$ et, en coupe dans la même région, des **lignes quasi rectilignes, axiales, sans épanouissement notable** et de répartition sensiblement uniforme. Ils justifient l'approximation locale $\vec B\simeq B_z(0,0)\vec u_z$. Le seul profil sur l'axe ne renseignerait pas sur l'uniformité transversale.

### Q10
#### Solution

Vers les extrémités du noyau, les lignes s'inclinent et une partie du flux gagne latéralement la culasse. Pour le flux axial $\Phi_z(z)$ à travers un disque de rayon $a$ dans le noyau, la conservation du flux sur une tranche donne

$$\frac{\mathrm d\Phi_z}{\mathrm dz}=-2\pi a B_r(a^-,z)$$

Du côté $z>0$, un flux radial sortant accompagne donc une diminution du flux axial. L'épanouissement des lignes explique la baisse de $B_z$ ; le phénomène est symétrique du côté $z<0$.

### Q11
#### Solution

D'après H1 à H3, une spire en regard du noyau enlace le flux $SKi_p$ ; une spire hors recouvrement n'enlace pas de flux axial. Pour une longueur de recouvrement $\ell$, le flux totalisé est $n\ell SKi_p$.

Au centre, les deux longueurs de recouvrement sont égales. Avec la géométrie de course utilisée dans la suite, le recouvrement centré vaut $L_{\max}$ : c'est la longueur qui disparaît d'un côté à la limite de course. On obtient

$$\boxed{M_1=M_2=M_0=nL_{\max}SK}$$

L'identification de cette longueur à $L_{\max}$ est géométrique ; sans la cote de la figure, le résultat général est $M_0=n\ell SK$ pour le recouvrement centré $\ell$.

### Q12
#### Solution

À vide au secondaire, l'impédance primaire est $R_p+\mathrm j\omega L_p$. Si $I_p$ est l'amplitude du courant et $U_{\mathrm{sec}}$ celle de la tension d'un secondaire,

$$I_p=\frac{U_p}{\sqrt{R_p^2+(\omega L_p)^2}}$$

$$U_{\mathrm{sec}}=\omega M_0 I_p$$

Avec $U_{\mathrm{sec}}=1{,}5\,\mathrm V$, $U_p=10\,\mathrm V$ et $\omega=2\pi f\simeq 3{,}0\times10^4\,\mathrm{s^{-1}}$ suivant l'approximation fournie, on trouve

$$\boxed{M_0=\frac{U_{\mathrm{sec}}}{\omega U_p}\sqrt{R_p^2+(\omega L_p)^2}\simeq 1{,}0\,\mathrm{mH}}$$

## Partie II — Déplacement du noyau

On note désormais $z$ le déplacement du centre du noyau. On numérote 2 le secondaire dont le recouvrement augmente pour $z>0$ et on compte les tensions d'enroulement positivement à la borne homologue. La permutation des numéros sur le dessin permuterait $M_1,M_2$ et changerait le signe de $u_2-u_1$.

### Q13
#### Solution

Soit $N_{p,\mathrm{act}}$ le nombre de spires du primaire en regard du noyau. Dans la course utile, la translation change le partage entre les secondaires, mais pas le nombre de spires actives du primaire : son recouvrement utile est constant. Le flux propre totalisé est $N_{p,\mathrm{act}}SKi_p$. Ainsi

$$\boxed{L_p=N_{p,\mathrm{act}}SK=\text{constante}}$$

Cette conclusion utilise à la fois le recouvrement constant du primaire et la conservation du modèle $B_m=Ki_p$.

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

À position fixée et secondaires ouverts, $u_j=M_j\,\mathrm di_p/\mathrm dt$. La connexion en opposition donne

$$\boxed{u_s=\frac{2M_0z}{L_{\max}}\frac{\mathrm di_p}{\mathrm dt}}$$

La constante demandée vaut **$+2$** dans les conventions précisées, et $-2$ si l'on inverse le repérage différentiel. Si $z$ varie sensiblement pendant la mesure, il faut dériver tout le flux différentiel : le terme supplémentaire est $2M_0i_p\dot z/L_{\max}$.

### Q17
#### Solution

Pour $i_p=I_p\sin(\omega t+\varphi)$, l'amplitude de la tension utile est

$$\boxed{A(z)=\frac{2M_0\omega I_p}{L_{\max}}|z|}$$

Son graphe est un **V**, de minimum nul en $z=0$. Les deux positions opposées donnent des tensions en opposition de phase : $u_s$ est en phase avec $\mathrm di_p/\mathrm dt$ pour $z>0$, en opposition pour $z<0$.

Un redresseur suivi d'un filtre passe-bas donne une tension proportionnelle à $A$. Pour conserver le signe, on peut multiplier $u_s$ par une sinusoïde de référence en phase avec $\mathrm di_p/\mathrm dt$, puis filtrer : c'est la **détection synchrone**.

## Partie III — Conditionnement du signal

La figure 8 manque dans l'extrait. Pour Q18 à Q22, on explicite la solution pour la boucle **inverseur, intégrateur inverseur, comparateur à hystérésis inverseur**, avec $v_e=v_s$. On note $R_1$ la résistance d'entrée de l'inverseur, $R_2$ sa résistance de retour ; dans le pont du comparateur, $R_b$ est reliée à la masse, $R_h$ à la sortie, avec $\{R_b,R_h\}=\{R_3,R_4\}$. Ces affectations sont à vérifier sur le schéma, et non déductibles des seuls noms des composants.

### Q18
#### Solution

L'ALI idéal a un gain différentiel en boucle ouverte infini, des courants d'entrée nuls et une impédance de sortie nulle. En régime linéaire, $v_+=v_-$ ; en saturation, la sortie prend l'une des valeurs $\pm V_{\mathrm{sat}}$.

Dans la boucle décrite, **A1 et A2** fonctionnent avec contre-réaction sur l'entrée inverseuse, en régime linéaire dans leur domaine de sortie. **A3**, à réaction positive, commute entre les deux saturations.

### Q19
#### Solution

Les nœuds inverseurs de A1 et A2 sont à la masse virtuelle. La loi des nœuds, appliquée d'abord aux deux résistances, puis à la résistance $R$ et au condensateur $C$, donne

$$\boxed{v_1=-\frac{R_2}{R_1}v_e}$$

$$\boxed{\frac{\mathrm dv_2}{\mathrm dt}=-\frac{v_1}{RC}}$$

La seconde relation s'intègre en tenant compte de la tension initiale du condensateur.

### Q20
#### Solution

On pose $\beta=R_b/(R_b+R_h)$ et $E=\beta V_{\mathrm{sat}}$. La tension différentielle du comparateur vaut $\beta v_s-v_2$. La saturation haute persiste tant que $v_2<E$ ; la saturation basse persiste tant que $v_2>-E$. Dans l'intervalle entre seuils, l'état dépend de l'histoire.

```text
v_s
+V_sat          ┌──────────→──────────┐
                ↑                     ↓
−V_sat          └──────────←──────────┘
               −E                    +E       v₂ →
```

À la montée, la sortie passe de $+V_{\mathrm{sat}}$ à $-V_{\mathrm{sat}}$ en $+E$ ; à la descente, elle remonte en $-E$. Hors du cycle, $v_2<-E$ impose la saturation haute, $v_2>E$ la saturation basse.

### Q21
#### Solution

Soit $g=R_2/R_1$. La fermeture $v_e=v_s$ donne $\dot v_2=g v_s/(RC)$. La pente a pour module $q=gV_{\mathrm{sat}}/(RC)$. En partant du seuil bas, le chronogramme commun est défini par les points suivants, reliés par des rampes pour $v_2$ et des paliers pour $v_s$ :

| Instant | $0^+$ | $T/4$ | $T/2^-$ | $T/2^+$ | $3T/4$ | $T^-$ |
|---|---:|---:|---:|---:|---:|---:|
| $v_2$ | $-E$ | $0$ | $E$ | $E$ | $0$ | $-E$ |
| $v_s$ | $+V_{\mathrm{sat}}$ | $+V_{\mathrm{sat}}$ | $+V_{\mathrm{sat}}$ | $-V_{\mathrm{sat}}$ | $-V_{\mathrm{sat}}$ | $-V_{\mathrm{sat}}$ |

À $T$, $v_s$ repasse en saturation haute. **La tension triangulaire est $v_t=v_2$.** Une demi-période correspond au parcours $2E$ à la vitesse $q$, d'où

$$\boxed{T=4RC\,\frac{R_1}{R_2}\frac{R_b}{R_3+R_4}}$$

Le numérateur du dernier rapport est $R_3$ si $R_3$ est au pied du pont, $R_4$ si c'est $R_4$.

### Q22
#### Solution

Pour les résistances égales deux à deux, $g=1$ et $\beta=1/2$. Alors $T=2RC$ et

$$\boxed{C=\frac{1}{2Rf}=2{,}5\times10^{-7}\,\mathrm F}$$

On peut laisser $C$ accessible à l'utilisateur ou rendre $R$ réglable. La fréquence varie alors sans modifier les seuils.

L'amplitude est fixée par le pont et la tension de saturation :

$$\boxed{E=\frac{R_b}{R_b+R_h}V_{\mathrm{sat}}}$$

À saturation donnée, la condition demandée est $R_b/R_h=0{,}22/0{,}78\simeq0{,}28$. Pour $V_{\mathrm{sat}}=15\,\mathrm V$, **$E=3{,}3\,\mathrm V$**.

### Q23
#### Solution

Avec l'origine de phase du sinus visé, le triangle croît de $0$ à $E$ entre $\theta=0$ et $\theta=1/4$. Ainsi

$$\boxed{v_t(\theta)=4E\theta\qquad(0\leq\theta\leq 1/4)}$$

### Q24
#### Solution

Les deux diodes opposées de la première cellule ont des tensions directes opposées. Elles ne peuvent être toutes deux à $+U_s$ puisque $U_s>0$. Pour une sortie positive, si le courant dans $r_1$ est nul, la tension de la cellule vaut $v_s$ ; le blocage est possible jusqu'à $U_s$ inclus. Au-delà, la diode orientée dans le sens passant impose sa chute $U_s$, d'où $i_1=(v_s-U_s)/r_1>0$. Ainsi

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

On note $b$ le coefficient de frottement fluide, dont le symbole est perdu dans l'extraction. On désigne par $Z_0$ l'abscisse relative de $G$ pour laquelle le ressort est à sa longueur à vide.

### Q33
#### Solution

À secondaires ouverts, l'énergie magnétique du système linéaire est $L_p i_p^2/2$. La force axiale s'obtient par dérivation de la coénergie, égale ici à cette énergie, **à courant fixé** :

$$\boxed{F_{\mathrm{em},z}=\frac12 i_p^2\frac{\mathrm dL_p}{\mathrm dz}=0}$$

En effet, $L_p$ est constante dans la course utile. La symétrie exclut une résultante transversale.

### Q34
#### Solution

Le poids n'a pas de composante sur l'axe de translation. Les forces axiales sont le rappel $-k(Z-Z_0)$ et le frottement $-b\dot Z$. Dans le référentiel terrestre, pour le boîtier fixe,

$$\boxed{m\ddot Z+b\dot Z+k(Z-Z_0)=0}$$

### Q35
#### Solution

À l'équilibre, le ressort n'exerce pas de force : **sa longueur vaut $\ell_0$**. Si $Z$ mesure la longueur du ressort depuis son point fixe, **$Z_0=\ell_0$**. Plus généralement, si le dessin comporte un décalage géométrique, $Z_0$ est défini par $\ell(Z_0)=\ell_0$.

Le noyau est solidaire de la masse. Avec $\sigma=\vec u_z\cdot\vec u_Z$ valant $+1$ pour des axes de même sens et $-1$ pour des axes opposés, le réglage du zéro donne

$$\boxed{z=\sigma(Z-Z_0)}$$

### Q36
#### Solution

L'équation caractéristique en $Z-Z_0$ est $mp^2+bp+k=0$. Le retour sans oscillation nécessite des racines réelles négatives, soit $b^2\geq4mk$ pour $b>0$. La valeur minimale correspond au régime critique :

$$\boxed{b_{\min}=2\sqrt{mk}}$$

Pour un lâcher sans vitesse, le retour est alors monotone.

### IV.B — Étude simplifiée du boîtier mobile

### Q37
#### Solution

Notons $a_1=\ddot Z_1$. Par composition des translations,

$$\vec v_G=(v_1+\dot Z)\vec u_Z$$

$$\vec a_G=(a_1+\ddot Z)\vec u_Z$$

Le frottement dépend toujours de la vitesse **relative** $\dot Z$. La deuxième loi de Newton donne

$$\boxed{m\ddot Z+b\dot Z+k(Z-Z_0)=-ma_1}$$

Pour une accélération $a_1$ constante, les positions d'équilibre relatif sont

$$\boxed{Z'_0=Z_0-\frac{m}{k}a_1}$$

$$\boxed{z'_0=-\sigma\frac{m}{k}a_1}$$

La lecture finale indique **l'accélération algébrique du boîtier**, après étalonnage, et non sa vitesse.

### Q38
#### Solution

Notons $G_F$ le gain **algébrique** du moteur, en $\mathrm{N\,V^{-1}}$, de sorte que $F_Z=G_F V_{\mathrm{out}}$, et $K'_s$ la sensibilité telle que $V_{\mathrm{out}}=K'_s z$. Le symbole et le signe éventuel du gain de force ne sont pas lisibles dans l'extrait. La raideur effective est

$$k_{\mathrm{eff}}=k-\sigma G_F K'_s$$

Pour une force de rappel asservie, $-\sigma G_F K'_s>0$. En ajoutant la force motrice au bilan de Q37, on obtient

$$\boxed{m\ddot Z+b\dot Z+k_{\mathrm{eff}}(Z-Z_0)=-ma_1}$$

$$\boxed{m\ddot z+b\dot z+k_{\mathrm{eff}}z=-\sigma ma_1}$$

Pour $a_1$ constante et $k_{\mathrm{eff}}>0$, l'équilibre est stable et

$$\boxed{z_{\mathrm{eq}}=-\frac{\sigma m}{k_{\mathrm{eff}}}a_1}$$

$$\boxed{V_{\mathrm{out,eq}}=-\frac{\sigma mK'_s}{k_{\mathrm{eff}}}a_1}$$

La tension finale est donc une **mesure électrique signée de l'accélération**.

Le réglage le plus rapide sans oscillation est le réglage critique $b^2=4mk_{\mathrm{eff}}$. À $b>b_{\min}$ fixé, il faut choisir le gain de rappel tel que

$$\boxed{-\sigma G_F K'_s=\frac{b^2}{4m}-k}$$

Le pôle double est $-b/(2m)$. Le temps caractéristique est **$\tau=2m/b$** et le temps d'établissement est de quelques $\tau$. Par exemple, pour un échelon d'accélération à partir du repos, l'erreur relative au déplacement final vaut $(1+t/\tau)e^{-t/\tau}$ en module : le temps de réponse à $5\,\%$ est **$t_{5\,\%}\simeq4{,}7\tau$**. Un temps d'établissement précis suppose une tolérance spécifiée.

## Bilan

Le déplacement conserve la somme des mutuelles mais fait varier leur différence linéairement. Une mesure d'amplitude seule donne $|z|$ ; la phase ou la comparaison des deux tensions secondaires restitue le signe. Le rapport différence sur somme élimine le facteur commun d'excitation. Dans l'accéléromètre, l'accélération constante impose un déplacement relatif opposé à celle-ci dans l'axe mécanique ; la force commandée modifie la raideur et permet de régler la dynamique de la mesure.
